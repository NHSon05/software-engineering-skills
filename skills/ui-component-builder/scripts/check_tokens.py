#!/usr/bin/env python3
"""Check WCAG 2.2 AA contrast of the semantic tokens in light and dark. Usage: check_tokens.py [tokens.css]"""
import re
import sys
from pathlib import Path

STATUS=("primary","danger","warning","success","info")
SURFACES=("background","card","popover","muted","accent","secondary")
# (text or control color, surface, minimum ratio)
PAIRS=[(f"{s}-foreground" if s!="background" else "foreground",s,4.5) for s in SURFACES+STATUS]
PAIRS+=[(c,s,4.5) for c in STATUS+("muted-foreground",) for s in ("background","card","popover")]
PAIRS+=[(c,s,3) for c in ("input","ring") for s in ("background","card","popover")]

def variables(css,selector):
    css=re.sub(r"/\*.*?\*/","",css,flags=re.S)
    blocks=re.findall(r"(?m)^\s*"+re.escape(selector)+r"\s*\{([^}]*)\}",css)
    return {k:v.strip() for b in blocks for k,v in re.findall(r"--([\w-]+)\s*:\s*([^;]+);",b)}

def rgb(name,tokens,seen=()):
    if name not in tokens: raise ValueError(f"missing token --{name}")
    if name in seen: raise ValueError(f"circular token --{name}")
    value=tokens[name]
    ref=re.fullmatch(r"var\(--([\w-]+)\)",value)
    if ref: return rgb(ref[1],tokens,seen+(name,))
    # shortcut: 6-digit hex only, add oklch() conversion when a project needs it
    if not re.fullmatch(r"#[0-9a-fA-F]{6}",value): raise ValueError(f"--{name}: only #rrggbb is supported, got {value}")
    return tuple(int(value[i:i+2],16)/255 for i in (1,3,5))

def luminance(color):
    r,g,b=(c/12.92 if c<=0.04045 else ((c+0.055)/1.055)**2.4 for c in color)
    return 0.2126*r+0.7152*g+0.0722*b

def contrast(a,b):
    hi,lo=sorted((luminance(a),luminance(b)),reverse=True)
    return (hi+0.05)/(lo+0.05)

def failures(css):
    light=variables(css,":root")
    out=[]
    for theme,tokens in (("light",light),("dark",{**light,**variables(css,".dark")})):
        checks=[(f"{fg} on {bg}",rgb(fg,tokens),rgb(bg,tokens),need) for fg,bg,need in PAIRS]
        for s in STATUS: # Alert/Badge style: text-danger on bg-danger/10
            for surface in ("background","card"):
                fg,under=rgb(s,tokens),rgb(surface,tokens)
                checks.append((f"{s} on {s}/10 over {surface}",fg,tuple(0.1*a+0.9*b for a,b in zip(fg,under)),4.5))
        out+=[f"{theme}: {label} = {contrast(a,b):.2f}, needs {need}" for label,a,b,need in checks if contrast(a,b)<need]
    return out

def main():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/"assets"/"tokens.css"
    try: bad=failures(path.read_text(encoding="utf-8"))
    except (OSError,ValueError) as e: sys.exit(f"error: {e}")
    if bad: sys.exit("\n".join(bad))
    print("All token pairs meet WCAG AA contrast in light and dark.")
if __name__=="__main__":main()
