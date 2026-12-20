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
    zf = lambda x: fs._world(x, cg)[2]
    for k in range(12):
        x0 = base + np.r_[rng.normal(0, .3, 3), rng.normal(0, .6, 3)]
        if k % 4 == 0: x0[3:] = rng.normal(0, 2.0, 3)
        r = minimize(zf, x0, constraints=cons, method="SLSQP", options={"maxiter": 800, "ftol": 1e-13})
        if r.status not in (0, 8): continue
        if not feasible_pose_ok(anchors, pts, lengths, r.x): continue
        if not fs._balanced(anchors, pts, cg, lengths, r.x): continue
        # prueba de minimo local: perturbar 1e-3..3e-2 y bajar con tolerancia comun
        lower = 0
        for q in range(6):
            sc = [1e-3, 1e-2, 3e-2][q % 3]
            xp = r.x + rng.normal(0, sc, 6)
            r2 = minimize(zf, xp, constraints=cons, method="SLSQP", options={"maxiter": 800, "ftol": 1e-10})
            if feasible_pose_ok(anchors, pts, lengths, r2.x) and r2.fun < r.fun - 1e-4:
                lower += 1
        key = f"st{r.status}_{'notmin' if lower else 'localmin'}"
        stat[key] += 1
        if lower and r.status == 8: ex.append((i, n, kind, mode, float(r.fun), lower))
print("elapsed", time.time()-t0)
for k, v in sorted(stat.items()): print(k, v)
print(len(ex), ex[:8])
