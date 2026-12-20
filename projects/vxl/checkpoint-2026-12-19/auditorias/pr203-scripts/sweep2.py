import sys, json, collections
from common import *
seed = int(sys.argv[1]); N = int(sys.argv[2]); kinds = sys.argv[3].split(",")
rng = np.random.default_rng(seed)
stat = collections.Counter(); ex = []
t0 = time.time()
for i in range(N):
    n = int(rng.choice([3, 4])); kind = str(rng.choice(kinds))
    anchors, pts, cg, lengths, mode = make_case(rng, n, kind)
    sq = lengths**2
    cons = [{"type": "ineq", "fun": lambda x: sq - np.sum((fs._world(x, pts)-anchors)**2, axis=1)}]
    base = np.r_[anchors.mean(0) - pts.mean(0) - [0, 0, float(lengths.mean())], 0, 0, 0]
    finals = []
    for k in range(40):
        x0 = base + np.r_[rng.normal(0, .3, 3), rng.normal(0, .6, 3)]
        if k % 5 == 0: x0[3:] = rng.normal(0, 2.0, 3)
        for ftol in (1e-10, 1e-13):
            r = minimize(lambda x: fs._world(x, cg)[2], x0, constraints=cons, method="SLSQP", options={"maxiter": 800, "ftol": ftol})
            feas = feasible_pose_ok(anchors, pts, lengths, r.x)
            bal = feas and fs._balanced(anchors, pts, cg, lengths, r.x)
            finals.append((ftol, r.status, feas, bal, float(r.fun), r.x))
    good = [f for f in finals if f[1] == 0 and f[2]]
    if not good: stat["no_success_ref"] += 1; continue
    zref = min(f[4] for f in good)
    stat["cases"] += 1
    for ftol, st, feas, bal, fun, x in finals:
        key = f"ftol{ftol:g}_st{st}_{'feas' if feas else 'infeas'}_{'bal' if bal else 'nobal'}_{'min' if fun<=zref+1e-4 else 'HIGH'}"
        stat[key] += 1
        if st == 8 and bal and fun > zref + 1e-4:
            ex.append((i, n, kind, mode, float(fun), float(zref)))
print("elapsed", time.time()-t0)
for k, v in sorted(stat.items()): print(k, v)
print("status8+balanced+higher-than-ref:", len(ex)); print(ex[:10])
