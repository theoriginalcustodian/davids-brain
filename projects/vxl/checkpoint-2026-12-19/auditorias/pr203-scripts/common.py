import os
import sys, math, time
import numpy as np
WT = os.environ["VXL_REPO"] + "/scripts"
sys.path.insert(0, WT)
import frame_statics as fs
from scipy.optimize import minimize

def circle(n, radius=2.5, start=90.0):
    a = np.radians(start + np.arange(n) * 360.0 / n)
    return np.c_[radius*np.cos(a), radius*np.sin(a), np.zeros(n)]

def make_case(rng, n, kind):
    """Devuelve anchors, points, cg, lengths"""
    R = rng.uniform(1.0, 3.0)
    if n == 3:
        pts = circle(3, R, rng.uniform(0, 360))
    else:
        pts = circle(4, R, rng.uniform(0, 360))
    # perturb points a bit (non regular)
    pts = pts + np.c_[rng.normal(0, .15, (n, 2)), np.zeros(n)]
    cz = rng.uniform(-1.0, 0.8) if kind in ("mix",) else (rng.uniform(-0.8, -0.05) if kind == "below" else rng.uniform(0.05, 1.0))
    cg = np.array([rng.normal(0, .3), rng.normal(0, .3), cz])
    h = rng.uniform(1.5, 4.0)
    anchors = pts + np.c_[rng.normal(0, .3, (n, 2)), np.full(n, h)]
    # lengths: from tilt geometry or random unequal
    mode = rng.choice(["tilt", "unequal"])
    ref_len = np.linalg.norm(anchors - pts, axis=1)
    if mode == "tilt":
        tilt = rng.uniform(3, 70)
        az = rng.uniform(0, 360)
        lengths = np.array(fs.lengths_for_tilt(anchors, pts, tilt, az))
    else:
        lengths = ref_len + rng.uniform(-0.15, 0.6, n)
    return anchors, pts, cg, lengths, mode

def feasible_pose_ok(anchors, points, lengths, x):
    w = fs._world(x, points)
    return bool((lengths**2 - np.sum((w-anchors)**2, axis=1) > -1e-7).all())

def reference(anchors, points, cg, lengths, rng, nstart=40):
    """minimo global aproximado: muchos arranques aleatorios con ftol 1e-10; devuelve (fun, x, n_success)"""
    sq = lengths**2
    cons = [{"type": "ineq", "fun": lambda x: sq - np.sum((fs._world(x, points)-anchors)**2, axis=1)}]
    base = np.r_[anchors.mean(0) - points.mean(0) - [0, 0, float(lengths.mean())], 0, 0, 0]
    best = None; ns = 0; funs = []
    for k in range(nstart):
        x0 = base + np.r_[rng.normal(0, .3, 3), rng.normal(0, .6, 3)]
        if k % 5 == 0:  # arranque cerca de pose volteada
            x0[3:] = rng.normal(0, 2.0, 3)
        r = minimize(lambda x: fs._world(x, cg)[2], x0, constraints=cons, method="SLSQP", options={"maxiter": 800, "ftol": 1e-10})
        if r.success and feasible_pose_ok(anchors, points, lengths, r.x):
            ns += 1; funs.append(r.fun)
            if best is None or r.fun < best[0]: best = (r.fun, r.x)
    return best, ns, funs
