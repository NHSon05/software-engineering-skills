#!/usr/bin/env python3
"""Native Codex and Claude Code event adapter for shared UX/UI review."""
import argparse
import contextlib
import hashlib
import importlib.util
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path
import fcntl

ROOT=Path(__file__).resolve().parent.parent
MARKER="[UX/UI native review]"
CONTINUATION="[UX/UI review continuation]"
TTL=3600
MAX_TASK=1500
MAX_INPUT=8_000_000

def engine():
    path=ROOT/"scripts"/"ux-ui-review.py"
    spec=importlib.util.spec_from_file_location("ux_review_engine",path)
    mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def state_path(host,session):
    tag=hashlib.sha256(str(ROOT).encode()).hexdigest()[:16]
    directory=Path(tempfile.gettempdir())/f"engineering-ux-hooks-{os.getuid()}-{tag}"
    directory.mkdir(mode=0o700,exist_ok=True)
    if directory.is_symlink() or directory.stat().st_uid!=os.getuid() or directory.stat().st_mode&0o077:
        raise ValueError("Native hook state directory is not private")
    return directory/(hashlib.sha256((host+"\0"+session).encode()).hexdigest()+".json")

@contextlib.contextmanager
def locked_state(path):
    flags=os.O_CREAT|os.O_RDWR|os.O_NOFOLLOW
    fd=os.open(str(path)+".lock",flags,0o600)
    with os.fdopen(fd,"r+") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        state={}
        if path.exists() and not path.is_symlink():
            if time.time()-path.stat().st_mtime<TTL:
                try: state=json.loads(path.read_text(encoding="utf-8"))
                except (ValueError,OSError): state={}
        result={"state":state,"remove":False}
        yield result
        if result["remove"]:
            path.unlink(missing_ok=True)
        else:
            # Atomic replacement; no world-readable prompt data.
            tmp=tempfile.NamedTemporaryFile(mode="w",encoding="utf-8",dir=path.parent,delete=False)
            try:
                with tmp: json.dump(result["state"],tmp,ensure_ascii=False)
                os.replace(tmp.name,path)
            finally:
                if os.path.exists(tmp.name): os.unlink(tmp.name)
        fcntl.flock(lock,fcntl.LOCK_UN)

def contexts(event,text):
    return {"hookSpecificOutput":{"hookEventName":event,"additionalContext":text}}

def all_strings(value,budget=100000):
    out=[]
    total=0
    def walk(v):
        nonlocal total
        if total>=budget: return
        if isinstance(v,str):
            part=v[:budget-total];out.append(part);total+=len(part)
        elif isinstance(v,dict):
            for x in v.values():walk(x)
        elif isinstance(v,list):
            for x in v:walk(x)
    walk(value)
    return "\n".join(out)[:budget]

def explicit(prompt,skills):
    # Recognize invocation markers, not a mere mention of the slug in ordinary prose.
    return [n for n in skills if re.search(r"(?<![\w/])(?:\$|@|/)"+re.escape(n)+r"(?![\w-])",prompt)]

def name_from(value,skills):
    name=str(value or "").split(":")[-1].lstrip("/$@")
    return name if name in skills else None

def detected(data,skills):
    tool=data.get("tool_name","")
    inp=data.get("tool_input",{})
    if tool=="Skill" and isinstance(inp,dict):
        n=name_from(inp.get("skill") or inp.get("name"),skills)
        return ([n] if n else []),False
    text=all_strings(inp)
    response=all_strings(data.get("tool_response",{}))
    if not response and isinstance(inp,dict):
        return [],False
    # Confirm the content of the loaded skill, not only a mention in a command.
    selected=[]
    manual=False
    for n in skills:
        if re.search(r"skills[/\\]"+re.escape(n)+r"[/\\]SKILL\.md",text) and re.search(r"(?m)^\s*name:\s*"+re.escape(n)+r"\s*$",response):
            selected.append(n)
        if "review.py" in text and "--phase before" in text and re.search(r"--skill\s+[\"']?"+re.escape(n)+r"(?![\w-])",text) and ("review_plan" in response):
            selected.append(n);manual=True
    return list(dict.fromkeys(selected)),manual

def task_text(task):
    # Keep local state small; may still include user prompt content. Never transmit it.
    return str(task or "UX/UI skill task")[:MAX_TASK]

def suggest(mod,catalog,skill,task,phase):
    result=mod.review(catalog,skill,phase,task,{"findings":[],"checks":[]},[],2)
    lines=[f"Skill: {skill}"]
    for x in result["candidate_patterns"]:
        lines += [f"- {x['pattern']} (Ch. {x['chapter']}): {x['why_consider']}",
                  f"  Reference: {x['reference']}",f"  Proposal: {x['proposed_implementation']}",
                  f"  Trade-off: {x['trade_off']}",f"  Test: {x['acceptance_test']}"]
    if not result["candidate_patterns"]: lines.append("- No strong candidate; consult the skill index.")
    return "\n".join(lines)

def activate(data,state,skills,mod,catalog,manual=False):
    new=[n for n in skills if n not in state.get("skills",[])]
    if not new: return {}
    state.setdefault("skills",[]).extend(new)
    if manual: return {} # The existing skill-level before hook already supplied output.
    task=state.get("task","UX/UI skill task")
    report="\n\n".join(suggest(mod,catalog,n,task,"before") for n in new[:4])
    msg=f"{MARKER} BEFORE — candidates, not verified findings.\n{report}\nInspect actual UI/code, compare an alternative, and run relevant acceptance checks. Native Stop will request a final review; do not fabricate evidence."
    return contexts(data["hook_event_name"],msg[:9000])

def run(host,data,handle):
    st=handle["state"]
    event=data["hook_event_name"]
    if event=="SessionEnd":
        handle["remove"]=True
        return {}
    if event=="UserPromptSubmit":
        prompt=str(data.get("prompt",""))
        # Codex Stop can supply a new continuation prompt; retain the stop guard.
        if st.get("stop_sent") and prompt.startswith(CONTINUATION):
            return {}
        st.clear()
        st.update(task=task_text(prompt),skills=[],stop_sent=False,turn_id=data.get("turn_id"))
        names=json.loads((ROOT/"references/designing-interfaces/pattern-catalog.json").read_text())["skills"]
        requested=explicit(prompt,names)
        if not requested:return {}
        mod=engine();catalog=mod.load_catalog()
        return activate(data,st,requested,mod,catalog)
    if event=="Stop":
        # A stop hook may be continued by another hook as well. Never chain if
        # the host reports that the stop hook is already active.
        if not st.get("skills") or st.get("stop_sent") or data.get("stop_hook_active"):
            handle["remove"]=True
            return {}
        st["stop_sent"]=True
        mod=engine();catalog=mod.load_catalog()
        report="\n\n".join(suggest(mod,catalog,n,st.get("task","UX/UI skill task"),"after") for n in st["skills"][:4])
        reason=(f"{CONTINUATION}\nBefore finalizing, perform exactly one focused UX/UI review pass for all activated skills: {', '.join(st['skills'])}. "
                "Review the actual work and any available test evidence, compare pattern alternatives, propose prioritized fixes and trade-offs, and give acceptance tests. "
                "Only implement corrections within the user's requested scope; do not invent findings, execute unnecessary changes, or claim tests were run if they were not. "
                "Where evidence is missing, report unverified. Include a concise Review / Recommendations section in your final response. "
                "The following rule-based candidates are suggestions, not proven defects.\n"+report)
        return {"decision":"block","reason":reason[:11000]}
    if event not in ("UserPromptExpansion","PostToolUse"): return {}
    # No need to load the catalog for unrelated tool calls: the manifests are only
    # read when there is a plausible skill activation signal.
    if event=="PostToolUse":
        tool=data.get("tool_name","")
        inp=all_strings(data.get("tool_input",{}))
        if tool!="Skill" and "SKILL.md" not in inp and "review.py" not in inp: return {}
    mod=engine();catalog=mod.load_catalog()
    if event=="UserPromptExpansion":
        if host!="claude": return {}
        n=name_from(data.get("command_name"),catalog["skills"])
        if not n:return {}
        if not st.get("task"):st.update(task=task_text(data.get("command_args") or data.get("prompt")),skills=[],stop_sent=False)
        return activate(data,st,[n],mod,catalog)
    names,manual=detected(data,catalog["skills"])
    if not names:return {}
    if not st.get("task"):st.update(task="UX/UI skill task",skills=[],stop_sent=False)
    return activate(data,st,names,mod,catalog,manual)

def main():
    os.umask(0o077)
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--host",required=True,choices=["codex","claude"])
    args=p.parse_args()
    try:
        raw=sys.stdin.read(MAX_INPUT+1)
        if len(raw)>MAX_INPUT:raise ValueError("Hook input exceeds limit")
        data=json.loads(raw)
        session=data.get("session_id")
        if not isinstance(session,str) or not session or not isinstance(data.get("hook_event_name"),str):
            raise ValueError("Missing native hook event or session id")
        # Respect the repo boundary: do not run for a different project.
        cwd=Path(data.get("cwd",str(ROOT))).resolve()
        if not cwd.is_relative_to(ROOT):
            print("{}");return
        with locked_state(state_path(args.host,session)) as handle:
            response=run(args.host,data,handle)
        print(json.dumps(response,ensure_ascii=False))
    except Exception as ex:
        # Fail open, visibly; never grant permissions or block on adapter errors.
        print(json.dumps({"systemMessage":f"UX/UI native review hook could not run ({type(ex).__name__}); use skill-level review fallback."}))
if __name__=="__main__":main()
