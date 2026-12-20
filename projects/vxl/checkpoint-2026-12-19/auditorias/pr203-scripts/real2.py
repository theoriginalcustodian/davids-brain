import os
import sys, json, time
sys.path.insert(0, os.environ["VXL_REPO"] + "/scripts")
WT=os.environ["VXL_REPO"]
import numpy as np
import frames, frame_statics as fs
from scipy.optimize import nnls
spec = json.load(open(WT+"/specs/rig_spec.json", encoding="utf-8"))
real_solve = fs.solve_pose
calls = []
real_min = fs.minimize
cur = []
def wrap(fun, x0, **kw):
    r = real_min(fun, x0, **kw)
    cur.append((r.status, r.x.copy(), float(r.fun)))
    return r
fs.minimize = wrap
def spy(anchors, points, cg, lengths, start=None, follow=False):
    cur.clear()
    try:
        return real_solve(anchors, points, cg, lengths, start, follow)
    finally:
        calls.append((np.asarray(anchors,float), np.asarray(points,float), np.asarray(cg,float), np.asarray(lengths,float), list(cur)))
fs.solve_pose = spy
for f in frames.frames(spec):
    frames.sway_limit(spec, f); frames.analysis(spec)
def resid(anchors, points, cg, lengths, x):
    pose = fs._pose(x, points, cg); d = anchors-pose.points; dist=np.linalg.norm(d,axis=1)
    idx=np.where(dist>=lengths-fs.TAUT_TOL_M)[0]
    u=d[idx]/dist[idx,None]; full=np.vstack([u.T,np.cross(pose.points[idx]-pose.cg,u).T])
    return nnls(full,np.r_[0,0,1.0,0,0,0])[1]
r8=[];r0=[];dz=[]; mixed=0
for a,p,c,l,runs in calls:
    zs=[z for s,x,z in runs]; zmin=min(zs)
    st=[s for s,_,_ in runs]
    if 8 in st and 0 in st: mixed+=1
    for s,x,z in runs:
        rr=resid(a,p,c,l,x)
        (r8 if s==8 else r0 if s==0 else []).append(rr)
        if s==8: dz.append(z-zmin)
print("calls",len(calls),"mixed8and0",mixed)
for n,v in (("status8",r8),("status0",r0)):
    v=np.array(v); print(n,len(v),"resid median %.2e p95 %.2e max %.2e"%(np.median(v),np.percentile(v,95),v.max()), "tol",fs.RESIDUAL_TOL*5)
dz=np.array(dz); print("status8 dz vs best-in-call: max %.2e p95 %.2e"%(dz.max(),np.percentile(dz,95)))
