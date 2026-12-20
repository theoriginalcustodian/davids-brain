import sys, collections
from common import *
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2])
stat=collections.Counter(); ex=[]
for i in range(N):
    n=int(rng.choice([3,4])); R=rng.uniform(1.0,3.0)
    pts=circle(n,R,rng.choice([0,90]))
    cz=rng.choice([-0.3,0.0,0.3,0.8,1.5,3.0])
    cg=np.array([0,0,cz])
    h=rng.uniform(1.5,4.0)
    anchors=pts+[0,0,h]            # a plomo, simetrico
    mode=rng.choice(["eq","long1","tilt"])
    L=np.full(n,h)
    if mode=="long1": L[0]+=rng.uniform(0.01,0.5)
    if mode=="tilt": L=np.array(fs.lengths_for_tilt(anchors,pts,rng.uniform(2,80),rng.uniform(0,360)))
    sq=L**2
    cons=[{"type":"ineq","fun":lambda x: sq-np.sum((fs._world(x,pts)-anchors)**2,axis=1)}]
    zf=lambda x: fs._world(x,cg)[2]
    base=np.r_[anchors.mean(0)-pts.mean(0)-[0,0,float(L.mean())],0,0,0]
    starts=[base+j*np.array([0,0,0,1,1,0]) for j in (0,1e-2,-1e-2,5e-2)]  # los de solve_pose
    for x0 in starts:
        r=minimize(zf,x0,constraints=cons,method="SLSQP",options={"maxiter":800,"ftol":1e-13})
        if r.status not in (0,8) or not feasible_pose_ok(anchors,pts,L,r.x) or not fs._balanced(anchors,pts,cg,L,r.x): continue
        lower=0
        for q in range(8):
            xp=r.x+rng.normal(0,[1e-3,1e-2,3e-2][q%3],6)
            r2=minimize(zf,xp,constraints=cons,method="SLSQP",options={"maxiter":800,"ftol":1e-10})
            if feasible_pose_ok(anchors,pts,L,r2.x) and r2.fun<r.fun-1e-4: lower+=1
        stat[f"st{r.status}_{'SADDLE' if lower else 'min'}"]+=1
        if lower: ex.append((i,n,mode,cz,r.status,float(r.fun)))
print(dict(stat)); print(ex[:10])
