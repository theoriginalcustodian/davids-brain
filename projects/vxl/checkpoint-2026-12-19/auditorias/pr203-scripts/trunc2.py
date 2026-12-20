import sys, collections
from common import *
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
rows=[]; tot=0; acc=0; bad=0
for i in range(N):
    n=int(rng.choice([3,4])); anchors,p,c,l,mode=make_case(rng,n,"below"); a=anchors
    sq=l**2
    cons=[{"type":"ineq","fun":lambda x: sq-np.sum((fs._world(x,p)-a)**2,axis=1)}]
    x0=np.r_[a.mean(0)-p.mean(0)-[0,0,float(l.mean())],0,0,0]
    zf=lambda x: fs._world(x,c)[2]
    full=minimize(zf,x0,constraints=cons,method="SLSQP",options={"maxiter":800,"ftol":1e-13})
    if full.status not in (0,8): continue
    pf=fs._pose(full.x,p,c)
    try: lf=fs.chain_loads(a,pf,l,100.0)
    except fs.NoEquilibrium: continue
    for k in range(1,30):
        r=minimize(zf,x0,constraints=cons,method="SLSQP",options={"maxiter":k,"ftol":1e-13})
        tot+=1
        if r.status==0 or not feasible_pose_ok(a,p,l,r.x) or not fs._balanced(a,p,c,l,r.x): continue
        acc+=1
        pk=fs._pose(r.x,p,c)
        try: lk=fs.chain_loads(a,pk,l,100.0)
        except fs.NoEquilibrium: continue
        dt=abs(pk.tilt_deg-pf.tilt_deg); dm=max(abs(x.max_kg-y.max_kg) for x,y in zip(lk,lf)); dz=r.fun-full.fun
        rows.append((i,k,dt,dm,dz,mode))
print("trunc",tot,"accepted",acc)
R=np.array([(r[2],r[3],r[4]) for r in rows]); 
print("max tilt err deg %.3f max tension err kg(of 100) %.3f max dz %.4f"%tuple(R.max(0)))
big=[r for r in rows if r[2]>0.5 or r[3]>1.0]
print("accepted with tilt err>0.5deg or tension err>1kg:",len(big)); print(big[:6])
