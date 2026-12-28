#!/usr/bin/env python3
"""Evidence-aware UX review and pattern recommendation hook. No network or LLM calls."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "references" / "designing-interfaces" / "pattern-catalog.json"
STOP = set("a an and are as at be by can for from has have in is it of on or that the this to use users user when with without do not using need needs must should may all one each its your their".split())
# Small Vietnamese-to-English vocabulary assists retrieval, not language translation.
VI = {
    "tái sử dụng":"reuse existing component duplicate", "màu sắc":"color palette theme",
    "biến màu":"color variable token", "kiểu chữ":"typography text style", "chữ":"typography text",
    "thành phần":"component", "thiết kế hệ thống":"design system", "đồng nhất":"consistency semantic",
    "kích thước":"size spacing", "khoảng cách":"spacing gap", "tái cấu trúc":"migration refactor",
    "điều hướng":"navigation routes", "thanh bên":"sidebar navigation", "biểu mẫu":"form input",
    "tìm kiếm":"search", "lọc":"filter", "danh sách":"list collection", "bảng":"table",
    "nút":"button action", "nhập liệu":"input form", "lỗi":"error failure",
    "di động":"mobile touch", "giao diện":"interface", "bố cục":"layout",
    "chọn":"selection choose", "biểu đồ":"chart data visualization", "phân trang":"pagination",
    "học sinh":"student", "giáo viên":"teacher", "lớp học":"class", "xóa":"delete remove",
    "hoàn tác":"undo", "lưu":"save", "đăng nhập":"sign in", "tải":"loading",
    "kéo thả":"drag reorder", "chỉnh sửa":"edit", "tự động":"automation", "phản hồi":"feedback",
    "trạng thái":"status state", "chuyển trang":"navigation", "bàn phím":"keyboard",
    "thông báo":"notification reminder", "tương phản":"contrast", "điểm":"score",
    "khóa học":"course", "quyền":"permission", "bước":"step wizard", "lặp lại":"repeated repetition",
    "mất dữ liệu":"data loss", "thất bại":"failure", "hiển thị":"display"
}
def tokens(text):
    s = text.casefold()
    for vi,en in VI.items():
        if vi in s: s += " " + en
    result=set()
    for w in re.findall(r"[\w]+",s):
        if len(w)>2 and w not in STOP:
            if len(w)>4 and w.endswith("s"): w=w[:-1]
            result.add(w)
    return result

def match(query, pattern):
    query_tokens=tokens(query)
    name_tokens=tokens(pattern["name"])
    context=tokens(pattern["problem"]+" "+pattern["when"])
    hints=tokens(pattern["implementation"]+" "+pattern["example"])
    named=query_tokens & name_tokens
    problem=(query_tokens & context)-named
    extra=(query_tokens & hints)-named-problem
    score=4*len(named)+2*len(problem)+len(extra)
    return score, sorted(named|problem|extra)

def candidates(catalog,skill,query,limit=3):
    rows=[]
    for item in catalog["patterns"]:
        if skill!="ux-ui-audit" and item["skill"]!=skill: continue
        score,matched=match(query,item)
        if score>0: rows.append((score,item,matched))
    rows.sort(key=lambda r:(-r[0],r[1]["name"]))
    return [{"pattern":item["name"],"chapter":item["chapter"],"classification":item["classification"],
             "reference":item["reference"],"matched_terms":matched,
             "why_consider":item["when"],"proposed_implementation":item["implementation"],
             "trade_off":item["avoid"],"acceptance_test":item["test"],
             "status":"candidate_needs_agent_validation"} for _,item,matched in rows[:limit]]

def load_catalog():
    data=json.loads(CATALOG.read_text(encoding="utf-8"))
    for item in data["patterns"]:
        path=(ROOT/item["reference"]).resolve()
        if not any(path.is_relative_to(ROOT/"references"/area) for area in ("designing-interfaces", "design-system")):
            raise ValueError("Reference outside canonical directory: "+item["reference"])
        doc=path.read_text(encoding="utf-8")
        sections={}
        for block in re.split(r"(?m)^## ",doc)[1:]:
            title,_,body=block.partition("\n")
            sections[title.strip()]=body.strip()
        names={"problem":"Problem","when":"When to choose it","implementation":"Implementation procedure","avoid":"When not to choose it","example":"Example: education software","test":"Acceptance test"}
        for key,title in names.items():
            if not sections.get(title):
                raise ValueError(f"Missing {title} in {item['reference']}")
            val=sections[title]
            if key=="implementation": val=" ".join(re.sub(r"^\d+\.\s*","",line) for line in val.splitlines())
            if key=="test": val=re.sub(r"^- \[ \]\s*","",val.splitlines()[0])
            item[key]=val
    return data

def get_evidence(path):
    if path is None: return {"findings":[],"checks":[]}
    data=json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data,dict): raise ValueError("Evidence must be an object")
    for key in ("findings","checks"):
        data.setdefault(key,[])
        if not isinstance(data[key],list) or not all(isinstance(x,dict) for x in data[key]):
            raise ValueError(f"{key} must be a list of objects")
    for item in data["findings"]:
        if not isinstance(item.get("observation"),str) or not item["observation"].strip():
            raise ValueError("Each finding needs a nonempty observation")
        if item.get("status","unverified") not in ("observed","unverified"):
            raise ValueError("Finding status must be observed or unverified")
        if item.get("status")=="observed" and not str(item.get("evidence","")).strip():
            raise ValueError("Observed findings require a concrete evidence reference")
        if item.get("severity","unassessed") not in ("critical","high","medium","low","unassessed"):
            raise ValueError("Unsupported severity")
    for check in data["checks"]:
        if not isinstance(check.get("check"),str) or not check["check"].strip(): raise ValueError("Check needs a name")
        if check.get("status") not in ("pass","fail","not_tested"): raise ValueError("Check status must be pass, fail or not_tested")
        if check["status"] in ("pass","fail") and not str(check.get("evidence","")).strip(): raise ValueError("Tested checks need evidence")
    return data

def review(catalog,skill,phase,task,evidence,selected,limit):
    lookup={item["name"].casefold():item for item in catalog["patterns"] if skill=="ux-ui-audit" or item["skill"]==skill}
    bad=[x for x in selected if x.casefold() not in lookup]
    if bad: raise ValueError("Unknown pattern for skill: "+", ".join(bad))
    suggestions=candidates(catalog,skill,task,limit)
    selected_rows=[lookup[x.casefold()] for x in selected]
    rank={"critical":0,"high":1,"medium":2,"low":3,"unassessed":4}
    reviewed=[]
    for f in evidence["findings"]:
        severity=f.get("severity","unassessed")
        status=f.get("status","unverified")
        options=candidates(catalog,skill,task+" "+f["observation"],limit)
        reviewed.append({"observation":f["observation"],"evidence":str(f.get("evidence","")),
                         "evidence_status":status,"severity":severity,"impact":str(f.get("impact","not documented")),
                         "proposals":options,"next_step":"Review alternatives and test changes." if options else "Investigate the issue and choose a pattern manually; no reliable lexical match."})
    reviewed.sort(key=lambda f:rank[f["severity"]])
    tested=[c for c in evidence["checks"] if c["status"] in ("pass","fail")]
    failing=[c for c in tested if c["status"]=="fail"]
    state="review_plan" if phase=="before" else ("review_with_failures" if failing else "evidence_reviewed" if tested or reviewed else "unverified")
    return {"skill":skill,"phase":phase,"task":task,"review_state":state,
            "limitations":"Rule-based retrieval only. This hook does not inspect visual interfaces, execute tests, or certify usability. Agent-supplied evidence and judgments are not independently verified.",
            "candidate_patterns":suggestions,"findings":reviewed,
            "selected_patterns":[{"pattern":x["name"],"reference":x["reference"],"acceptance_test":x["test"]} for x in selected_rows],
            "acceptance_checklist":catalog["skills"][skill]["acceptance"],
            "checks":evidence["checks"],"failed_check_count":len(failing),
            "next_steps":["Inspect actual UI or code and record evidence before claiming a finding is observed.",
                          "Choose pattern(s) by task fit; compare alternatives and explain trade-offs.",
                          "Review relevant responsive, keyboard, focus, error, loading, and permission states.",
                          "Run acceptance tests where possible; label untested behavior explicitly."]}

def markdown(report):
    lines=["# UX/UI Review — "+report["skill"],"","**Phase:** "+report["phase"],"**State:** "+report["review_state"],"","**Task:** "+report["task"],"",report["limitations"],"","## Candidate patterns"]
    if not report["candidate_patterns"]: lines.append("- No useful lexical match; inspect the relevant chapter index manually.")
    for x in report["candidate_patterns"]:
        lines += [f"- **{x['pattern']}** (Chapter {x['chapter']}) — {x['why_consider']}",
                  f"  - Reference: {x['reference']}",f"  - Proposal: {x['proposed_implementation']}",f"  - Trade-off: {x['trade_off']}",f"  - Test: {x['acceptance_test']}"]
    lines += ["","## Evidence review"]
    if not report["findings"]: lines.append("- No findings supplied; existing-interface behavior remains unverified.")
    for f in report["findings"]:
        lines += [f"- **{f['severity']} / {f['evidence_status']}**: {f['observation']}",f"  - Evidence: {f['evidence'] or 'not supplied'}",f"  - Impact: {f['impact']}"]
        for opt in f["proposals"]:
            lines += [f"  - Consider {opt['pattern']}: {opt['proposed_implementation']}",f"    - Test: {opt['acceptance_test']}"]
    lines += ["","## Selected pattern tests"]
    for x in report["selected_patterns"]: lines.append(f"- {x['pattern']}: {x['acceptance_test']}")
    lines += ["","## Acceptance checklist"]+["- [ ] "+x for x in report["acceptance_checklist"]]
    lines += ["","## Test evidence"]
    for x in report["checks"]: lines.append(f"- {x['status']}: {x['check']} ({x.get('evidence','not supplied')})")
    if not report["checks"]: lines.append("- No executed tests recorded.")
    lines += ["","## Next steps"]+["- "+x for x in report["next_steps"]]
    return "\n".join(lines)+"\n"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--skill",required=True)
    p.add_argument("--phase",choices=["before","after"],required=True)
    p.add_argument("--task",required=True)
    p.add_argument("--evidence-file",type=Path,help="JSON evidence from agent's actual inspection/testing")
    p.add_argument("--selected-pattern",action="append",default=[])
    p.add_argument("--limit",type=int,default=3,choices=range(1,6))
    p.add_argument("--format",choices=["markdown","json"],default="markdown")
    args=p.parse_args()
    try:
        data=load_catalog()
        if args.skill not in data["skills"]: raise ValueError("Unknown skill: "+args.skill)
        report=review(data,args.skill,args.phase,args.task,get_evidence(args.evidence_file),args.selected_pattern,args.limit)
    except (OSError,ValueError) as e:
        p.error(str(e))
    print(json.dumps(report,ensure_ascii=False,indent=2) if args.format=="json" else markdown(report),end="")
if __name__=="__main__":
    main()
