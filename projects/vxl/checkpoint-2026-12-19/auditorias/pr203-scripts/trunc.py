import os
import sys, json, time, collections
sys.path.insert(0, os.environ["VXL_REPO"] + "/scripts")
WT=os.environ["VXL_REPO"]
import numpy as np
import frames, frame_statics as fs
from scipy.optimize import minimize
spec = json.load(open(WT+"/specs/rig_spec.json", encoding="utf-8"))
calls=[]; real_solve=fs.solve_pose
def spy(anchors, points, cg, lengths, start=None, follow=False):
    calls.append((np.array(anchors,float),np.array(points,float),np.array(cg,float),np.array(lengths,float)))
    return real_solve(anchors, points, cg, lengths, start, follow)
fs.solve_pose=spy
for f in frames.frames(spec): frames.sway_limit(spec,f)
print("problems",len(calls))
rng=np.random.default_rng(0)
worst=collections.defaultdict(float); acc=0; tot=0; rows=[]
for a,p,c,l in calls[::3]:
    sq=l**2
    cons=[{"type":"ineq","fun":lambda x: sq-np.sum((fs._world(x,p)-a)**2,axis=1)}]
    x0=np.r_[a.mean(0)-p.mean(0)-[0,0,float(l.mean())],0,0,0]
    full=minimize(lambda x: fs._world(x,c)[2],x0,constraints=cons,method="SLSQP",options={"maxiter":800,"ftol":1e-13})
    pf=fs._pose(full.x,p,c)
    try: lf=fs.chain_loads(a,pf,l,100.0)
    except fs.NoEquilibrium: continue
    for k in range(1,40):
        r=minimize(lambda x: fs._world(x,c)[2],x0,constraints=cons,method="SLSQP",options={"maxiter":k,"ftol":1e-13})
        tot+=1
        if not bool((sq-np.sum((fs._world(r.x,p)-a)**2,axis=1)>-1e-7).all()): continue
        if r.status==0 or not fs._balanced(a,p,c,l,r.x): continue
        acc+=1
        pk=fs._pose(r.x,p,c)
        try: lk=fs.chain_loads(a,pk,l,100.0)
        except fs.NoEquilibrium: continue
        dt=abs(pk.tilt_deg-pf.tilt_deg); dm=max(abs(x.max_kg-y.max_kg) for x,y in zip(lk,lf)); dz=r.fun-full.fun
        rows.append((k,dt,dm,dz))
print("truncated iterates",tot,"accepted as balanced",acc)
if rows:
    rows=np.array(rows); print("accepted: max tilt error deg %.3f, max tension error kg (W=100) %.3f, max z error m %.4f"%(rows[:,1].max(),rows[:,2].max(),rows[:,3].max()))
    print("iter k of accepted:", sorted(set(rows[:,0].astype(int)))[:20])
