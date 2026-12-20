import os
import sys, json, time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.environ["VXL_REPO"] + "/scripts")
WT=os.environ["VXL_REPO"]
import fs_old as fs
sys.modules["frame_statics"]=fs
import frames
spec = json.load(open(WT+"/specs/rig_spec.json", encoding="utf-8"))
fr = frames.frames(spec)
print([f["id"] for f in fr])
mode = sys.argv[1]
real = fs.minimize
cnt = {"n": 0, "s8": 0}
def wrap(fun, x0, **kw):
    r = real(fun, x0, **kw)
    cnt["n"] += 1
    if r.status == 8: cnt["s8"] += 1
    if mode == "force8":
        r.success, r.status = False, 8
    return r
fs.minimize = wrap
t0 = time.time()
for f in fr:
    frames._sway_limit.cache_clear(); frames._analysis.cache_clear()
    lim = frames.sway_limit(spec, f)
    a = frames.analysis(spec)[f["id"]]
    print(f["id"], lim, "err:", a.get("error"))
print("t", round(time.time()-t0,1), cnt)
