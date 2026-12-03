import json, os, re
W = re.compile(r"[^\W_]+")
def ws(s): return W.findall(s)
def nm(s): return [w for w in ws(s) if w[0].isupper() and w != "I"]
M = {}
for p in "happy yay wonderful delighted celebrate glad sunshine|sad sorry hug comfort gentle tissues heart|tired rest nap cozy recharge cheer pillow|anxious breathe steady safe calm slowly grounded|angry vent unfair fuming rant frustrating steam|excited thrilling buzzing woohoo eager ecstatic hype|lonely company together friend beside alone visit|bored game puzzle adventure explore riddle quest".split("|"):
    q = p.split()
    M[q[0]] = q[1:]
I = os.environ.get("MF_IN", "/input")
O = os.environ.get("MF_OUT", "/output")
f = [x for x in os.listdir(I) if x.endswith(".in")][0]
c = json.load(open(I + "/" + f))
name, mood, hist, msg = c["name"], c["mood"], c["history"], c["message"]
user = [h[6:] for h in hist if h.startswith("user: ")]
comp = [h[11:] for h in hist if h.startswith("companion: ")]
mw = set(w.lower() for w in ws(msg) if len(w) >= 3)
up = [l for l in user if any(len(w) >= 3 and w.lower() in mw for w in ws(l))]
R = []
for l in up:
    for n in nm(l):
        if n not in R: R.append(n)
MN = []
for n in nm(msg):
    if n not in MN: MN.append(n)
rem = []
if MN:
    e = "mentioned " + ", ".join(MN)
    rem = [e] if len(e) <= 100 else ["mentioned " + n for n in MN]
w = M[mood][0]
Rj = ", ".join(R)
A = f"Oh {name}, {w}. I remember {Rj}, and I am listening." if R else f"Oh {name}, {w}. Tell me more, I am listening."
B = f"{name}, {w}, I remember {Rj}." if R else f"{name}, {w}, tell me more."
C = f"Hey {name}, {w}! I remember {Rj}." if R else f"Hey {name}, {w}! Tell me more."
D = f"Oh {name}, {w}, {Rj}." if R else f"Oh {name}, {w}, tell me more."
E = f"{name}, {w}. {Rj}." if R else f"{name}, {w}."
last = " ".join(x.lower() for x in ws(comp[-1])) if comp else ""
r = None
for t in (A, B, C, D, E):
    if len(t) <= 400 and " ".join(x.lower() for x in ws(t)) != last:
        r = t
        break
if r is None:
    r = f"{name} {w} {' '.join(R)}"
    while " ".join(x.lower() for x in ws(r)) == last:
        r += " Always."
os.makedirs(O, exist_ok=True)
open(O + "/" + f[:-3] + ".out", "w").write(json.dumps({"reply": r, "remember": rem}) + "\n")
