import os
import sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
import fs_old

def run(mod, force8, args):
    rec = []
    real = mod.minimize
    def wrap(fun, x0, **kw):
        r = real(fun, x0, **kw)
        rec.append((r.status, bool(r.success), float(r.fun), r.x.copy()))
        if force8:
            r.success, r.status = False, 8
        return r
    mod.minimize = wrap
    try:
        try:
            pose = mod.solve_pose(*args)
            out = ("ok", pose)
        except mod.NoEquilibrium as e:
            out = (type(e).__name__, None)
    finally:
        mod.minimize = real
    return out, rec

seed = int(sys.argv[1]); N = int(sys.argv[2])
rng = np.random.default_rng(seed)
stat = collections.Counter(); rows = []
t0 = time.time()
for i in range(N):
    n = int(rng.choice([3, 4])); kind = str(rng.choice(["below", "above", "mix"]))
    anchors, pts, cg, lengths, mode = make_case(rng, n, kind)
    args = (anchors, pts, cg, lengths)
    ref, ns, funs = reference(anchors, pts, cg, lengths, rng)
    if ref is None: stat["ref_none"] += 1; continue
    zref = ref[0]
    (o_nat, rec) = run(fs, False, args)
    (o_f8, rec8) = run(fs, True, args)
    (o_old, _) = run(fs_old, False, args)
    (o_old8, _) = run(fs_old, True, args)
    for r in rec: stat[f"nat_status_{r[0]}"] += 1
    def z(o): return o[1].cg[2] if o[0] == "ok" else None
    row = dict(i=i, n=n, kind=kind, mode=mode, zref=zref, nat=o_nat[0], f8=o_f8[0], old=o_old[0], old8=o_old8[0],
               znat=z(o_nat), zf8=z(o_f8), zold=z(o_old),
               natstat=[r[0] for r in rec], natfun=[r[2] for r in rec], tilt_ref=None)
    rows.append(row)
    for lab in ("nat", "f8", "old"):
        zz = row["z"+lab]
        if zz is not None and zz > zref + 1e-4: stat[f"{lab}_HIGHER"] += 1
        if zz is not None and zz < zref - 1e-4: stat[f"{lab}_LOWER(ref weak)"] += 1
        stat[f"{lab}_{row[lab]}"] += 1
    stat["old8_"+row["old8"]] += 1
print("elapsed", time.time()-t0, "cases", len(rows))
for k, v in sorted(stat.items()): print(k, v)
json.dump(rows, open(f"sweep1_{seed}.json", "w"), default=float)
