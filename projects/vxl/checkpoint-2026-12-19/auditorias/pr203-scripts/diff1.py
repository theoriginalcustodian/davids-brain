import sys, collections, json
from common import *
import fs_old
rng=np.random.default_rng(int(sys.argv[1])); N=int(sys.argv[2]); fam=sys.argv[3]
def force(mod, args, force8):
    real=mod.minimize
    def w(fun,x0,**kw):
        r=real(fun,x0,**kw)
        if force8: r.success,r.status=False,8
        return r
    mod.minimize=w
    try:
        try: return ("ok",mod.solve_pose(*args))
        except mod.NoEquilibrium as e: return (type(e).__name__,None)
    finally: mod.minimize=real
stat=collections.Counter(); ex=[]
for i in range(N):
    if fam=="real":
        n=int(rng.choice([3,3,4,6])); R=rng.uniform(1.0,3.5); pts=circle(n,R,rng.uniform(0,360))
        pts[:,2]=0.14
        cg=np.array([rng.normal(0,.15),rng.normal(0,.15),rng.uniform(-0.4,0.1)])
        h=rng.uniform(2.5,8.0); anchors=pts*rng.uniform(0.9,1.1)+[0,0,h-0.14]
        anchors[:,:2]+=rng.normal(0,.2,(n,2))
        ref=pts+[0,0,0]; 
        L=np.array(fs.lengths_for_tilt(anchors,pts,rng.uniform(1,89),rng.uniform(0,360)))
    else:
        n=int(rng.choice([3,4])); R=rng.uniform(1.0,3.0); pts=circle(n,R,rng.choice([0,90]))
        cg=np.array([0,0,rng.choice([-0.3,0.0,0.3,0.8,1.5])]); h=rng.uniform(1.5,4.0); anchors=pts+[0,0,h]
        L=np.full(n,h); m=rng.choice(["eq","long1","tilt"])
        if m=="long1": L[0]+=rng.uniform(0.01,0.5)
        if m=="tilt": L=np.array(fs.lengths_for_tilt(anchors,pts,rng.uniform(2,80),rng.uniform(0,360)))
    args=(anchors,pts,cg,L)
    o_old=force(fs_old,args,False); o_new=force(fs,args,False); o_f8=force(fs,args,True)
    stat[f"old_{o_old[0]}"]+=1; stat[f"new_{o_new[0]}"]+=1; stat[f"f8_{o_f8[0]}"]+=1
    if o_old[0]=="ok" and o_f8[0]=="ok":
        dz=o_f8[1].cg[2]-o_old[1].cg[2]; dt=abs(o_f8[1].tilt_deg-o_old[1].tilt_deg)
        if abs(dz)>1e-6 or dt>1e-3:
            stat["f8_differs_from_old"]+=1; ex.append((i,n,round(float(dz),5),round(float(dt),4)))
            stat["f8_HIGHER" if dz>0 else "f8_LOWER"]+=1
    elif o_old[0]!=o_f8[0]: stat[f"old_{o_old[0]}__f8_{o_f8[0]}"]+=1; ex.append((i,n,o_old[0],o_f8[0]))
    if o_old[0]!=o_new[0]: stat[f"old_{o_old[0]}__new_{o_new[0]}"]+=1
    if o_old[0]=="ok" and o_new[0]=="ok" and abs(o_old[1].cg[2]-o_new[1].cg[2])>1e-6: stat["new_differs_from_old"]+=1
print(dict(stat)); print(ex[:12])
