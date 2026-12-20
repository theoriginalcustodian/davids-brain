"""Equilibrio de un marco rígido colgado de cadenas (PRELIMINAR).

Un marco (círculo, cuadrado de pantallas) cuelga de N cadenas que van de un punto fijo del techo a un punto
del marco. Cada cadena es inextensible y puede quedar floja. Acá no hay spec ni unidades de show: solo
geometría y estática, en metros y kilogramos-fuerza. Lo usa el cálculo de marcos inclinables.

Método
1. **Pose.** El marco queda donde su centro de gravedad está más bajo, sin que ninguna cadena se estire más
   que su largo (mínimo de energía potencial con topes de distancia). Vale para cualquier inclinación, hasta
   vertical, y dice sola qué cadenas quedan flojas.
2. **Reparto nominal.** Con las cadenas tensas y sus direcciones, las tensiones salen del equilibrio de fuerzas
   y momentos. Si las cadenas están casi paralelas (a plomo) y son más de tres, la geometría no fija el reparto:
   se informa el de cadenas iguales (el de menor norma, que es el de un cuerpo rígido sobre resortes iguales).
3. **Envolvente.** Lo máximo que puede tomar cada cadena con el marco en esa pose si las demás aflojan: programa
   lineal sobre el equilibrio vertical y de vuelco. Con tres cadenas tensas o menos ese equilibrio ya fija el
   reparto y la envolvente es el nominal; con cuatro o más a plomo llega a «dos enfrentadas se llevan todo». Es
   el valor para dimensionar sin celdas de carga.

No modela la elasticidad del marco ni de las cadenas, ni el balanceo (péndulo) durante el movimiento.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from scipy.optimize import linprog, minimize

TAUT_TOL_M = 1e-4          # una cadena está tensa si le falta menos que esto para su largo
RESIDUAL_TOL = 2e-3        # desequilibrio admitido en la pose numérica, como fracción del peso
PARALLEL_COND = 1e-2       # por debajo, las cadenas se consideran paralelas: el reparto no lo fija la geometría
_UP = np.array([0.0, 0.0, 1.0])


class NoEquilibrium(ValueError):
    """No hay pose de equilibrio con esas cadenas (largos imposibles o marco sin sostén)."""


@dataclass(frozen=True)
class Pose:
    x: tuple[float, ...]            # traslación (3) + vector de rotación (3)
    points: np.ndarray              # puntos del marco en el mundo (N, 3)
    cg: np.ndarray                  # centro de gravedad en el mundo (3,)
    tilt_deg: float                 # ángulo entre el plano del marco y la horizontal (0 nivelado, 90 vertical)
    low_azimuth_deg: float | None   # hacia dónde baja el marco (0 = +X, 90 = +Y); None si está nivelado


@dataclass(frozen=True)
class ChainLoad:
    taut: bool
    length_m: float          # distancia actual entre el punto del techo y el del marco
    angle_deg: float         # ángulo de la cadena respecto de la vertical
    nominal_kg: float        # tensión en el reparto nominal
    max_kg: float            # tensión máxima posible (envolvente)
    determinate: bool        # el reparto nominal lo fija la geometría
    vertical_kg: float       # componente vertical de max_kg (lo que carga el punto del techo hacia abajo)
    horizontal_kg: float     # componente horizontal de max_kg (tiro lateral sobre el punto del techo y el motor)
    direction: tuple[float, float, float]  # del marco hacia el techo, unitario


def _rotation(v: np.ndarray) -> np.ndarray:
    """Matriz de rotación del vector de rotación `v` (eje x ángulo en radianes; fórmula de Rodrigues)."""
    theta = math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2])
    k = np.array([[0.0, -v[2], v[1]], [v[2], 0.0, -v[0]], [-v[1], v[0], 0.0]])
    if theta < 1e-9:
        return np.eye(3) + k
    return np.eye(3) + (math.sin(theta) / theta) * k + ((1.0 - math.cos(theta)) / (theta * theta)) * (k @ k)


def _world(x: np.ndarray, p: np.ndarray) -> np.ndarray:
    """Puntos `p` (en ejes del marco; (3,) o (N, 3)) llevados al mundo con la pose `x`."""
    return p @ _rotation(x[3:]).T + x[:3]


def _pose(x: np.ndarray, points: np.ndarray, cg: np.ndarray) -> Pose:
    n = _world(np.r_[0.0, 0.0, 0.0, x[3:]], _UP)
    if n[2] < 0:
        n = -n
    tilt = math.degrees(math.acos(min(1.0, abs(n[2]))))
    az = math.degrees(math.atan2(n[1], n[0])) % 360 if tilt > 1e-6 else None  # la normal se inclina hacia el lado bajo
    return Pose(tuple(float(v) for v in x), _world(x, points), _world(x, cg), tilt, az)


def pose_at(x, points, cg) -> Pose:
    """La pose `x` (traslación + vector de rotación) como Pose, sin resolver nada: para seguir un movimiento desde
    una pose ya calculada."""
    return _pose(np.asarray(x, float), np.asarray(points, float), np.asarray(cg, float))


def euler_zyx_deg(rotation) -> tuple[float, float, float]:
    """Ángulos (x, y, z) en grados del vector de rotación dado, con R = Rz · Ry · Rx (ejes fijos, mano derecha).

    Es la convención de grandMA3 para la rotación de un fixture y para Rot X/Y/Z del MArker (medido en onPC
    2.5.1.1, 2026-12-09)."""
    r = _rotation(np.asarray(rotation, float))
    sy = -float(r[2, 0])
    if abs(sy) > 1 - 1e-9:  # Y a ±90°: X y Z giran sobre el mismo eje; todo ese giro se le da a X
        return math.degrees(math.atan2(-r[1, 2], r[1, 1])), math.copysign(90.0, sy), 0.0
    return (math.degrees(math.atan2(r[2, 1], r[2, 2])), math.degrees(math.asin(sy)),
            math.degrees(math.atan2(r[1, 0], r[0, 0])))


def rotation_between_deg(a, b) -> float:
    """Ángulo del giro que lleva de la rotación `a` a la `b` (vectores de rotación), en grados."""
    r = _rotation(np.asarray(b, float)) @ _rotation(np.asarray(a, float)).T
    return math.degrees(math.acos(max(-1.0, min(1.0, (float(np.trace(r)) - 1.0) / 2.0))))


def to_world(pose: Pose, pts) -> np.ndarray:
    """Puntos dados en ejes del marco, llevados al mundo con el marco en `pose`: (M, 3)."""
    return _world(np.array(pose.x), np.asarray(pts, float).reshape(-1, 3))


def solve_pose(anchors, points, cg, lengths, start: Pose | None = None, follow: bool = False) -> Pose:
    """Pose de equilibrio del marco.

    anchors: puntos del techo (N, 3). points: puntos de enganche en el marco, en ejes del marco (N, 3).
    cg: centro de gravedad en ejes del marco. lengths: largo de cada cadena. start: pose de partida.
    follow: seguir un movimiento paso a paso desde `start` (un solo arranque: no salta a otro equilibrio y es
    más rápido); sin follow se prueban varios arranques y queda el de centro de gravedad más bajo.
    """
    anchors, points, cg = (np.asarray(a, float) for a in (anchors, points, cg))
    lengths = np.asarray(lengths, float)
    if len(anchors) != len(points) or len(points) != len(lengths) or len(points) < 1:
        raise ValueError("anchors, points y lengths deben tener el mismo largo (al menos 1)")
    sq = lengths ** 2

    def slack(x: np.ndarray) -> np.ndarray:  # >= 0 en cada cadena: no se estira más que su largo
        return sq - np.sum((_world(x, points) - anchors) ** 2, axis=1)

    cons = [{"type": "ineq", "fun": slack}]
    if start is not None:
        x0 = np.array(start.x)
    else:  # marco nivelado debajo del centro de los puntos del techo
        x0 = np.r_[anchors.mean(0) - points.mean(0) - [0, 0, float(lengths.mean())], 0, 0, 0]
    best = None
    for jitter in (0.0, 1e-2, -1e-2, 5e-2):  # el mínimo puede no ser único (cadenas flojas): varios arranques
        if follow and start is not None and best is not None:
            break
        r = minimize(lambda x: _world(x, cg)[2], x0 + jitter * np.array([0, 0, 0, 1, 1, 0]), constraints=cons,
                     method="SLSQP", options={"maxiter": 800, "ftol": 1e-13})
        ok = r.success and bool((slack(r.x) > -1e-7).all())
        if ok and (best is None or r.fun < best.fun - 1e-9):
            best = r
    if best is None:
        raise NoEquilibrium("no se encontró una pose de equilibrio para esos largos de cadena")
    return _pose(best.x, points, cg)


def chain_loads(anchors, pose: Pose, lengths, weight_kg: float) -> list[ChainLoad]:
    """Tensión nominal y máxima de cada cadena con el marco en `pose` (ver el método en el encabezado)."""
    anchors = np.asarray(anchors, float)
    lengths = np.asarray(lengths, float)
    d = anchors - pose.points
    dist = np.linalg.norm(d, axis=1)
    u = d / dist[:, None]
    taut = dist >= lengths - TAUT_TOL_M
    idx = np.where(taut)[0]
    if len(idx) == 0:
        raise NoEquilibrium("ninguna cadena tensa")
    r = pose.points[idx] - pose.cg
    forces, moments = u[idx].T, np.cross(r, u[idx]).T           # (3, n) cada uno
    full = np.vstack([forces, moments])                        # Fx Fy Fz Mx My Mz
    b_full = np.r_[0, 0, weight_kg, 0, 0, 0]
    tip = np.vstack([forces[2], moments[0], moments[1]])       # Fz Mx My: peso y vuelco
    b_tip = np.r_[weight_kg, 0, 0]

    sv = np.linalg.svd(full, compute_uv=False)
    rank_needed = min(len(idx), 6)
    determinate = len(idx) <= 6 and sv[rank_needed - 1] / sv[0] > PARALLEL_COND
    nominal = np.linalg.lstsq(full if determinate else tip, b_full if determinate else b_tip, rcond=None)[0]
    if (nominal < -RESIDUAL_TOL * weight_kg).any():  # el de menor norma dio tirones negativos: el mejor sin ellos
        res = linprog(np.ones(len(idx)), A_eq=tip, b_eq=b_tip, bounds=[(0, None)] * len(idx))
        if res.status != 0:
            raise NoEquilibrium("las cadenas tensas no equilibran el marco en esa pose")
        nominal = res.x
    nominal = np.clip(nominal, 0, None)
    residual = float(np.abs(tip @ nominal - b_tip).max())
    if residual > RESIDUAL_TOL * max(weight_kg, 1.0) * 5:
        raise NoEquilibrium(f"la pose no está en equilibrio (desequilibrio {residual:.2f} kg)")

    # peso y vuelco son 3 ecuaciones: con hasta 3 cadenas tensas (no alineadas) fijan el reparto, no hay envolvente
    unique = len(idx) <= 3 and np.linalg.matrix_rank(tip, tol=PARALLEL_COND * np.linalg.norm(tip, 2)) == len(idx)
    eps = max(RESIDUAL_TOL * weight_kg, 1.5 * residual)
    a_ub, b_ub = np.vstack([tip, -tip]), np.r_[b_tip + eps, -(b_tip - eps)]
    out: list[ChainLoad] = []
    k = 0
    for i in range(len(lengths)):
        ang = math.degrees(math.acos(max(-1.0, min(1.0, u[i][2]))))
        if not taut[i]:
            out.append(ChainLoad(False, float(dist[i]), ang, 0.0, 0.0, True, 0.0, 0.0, tuple(map(float, u[i]))))
            continue
        mx = float(nominal[k])
        if not unique:
            c = np.zeros(len(idx))
            c[k] = -1
            hi = linprog(c, A_ub=a_ub, b_ub=b_ub, bounds=[(0, None)] * len(idx))
            mx = max(float(-hi.fun) if hi.status == 0 else mx, mx)
        out.append(ChainLoad(True, float(dist[i]), ang, float(nominal[k]), mx, bool(determinate),
                             mx * float(u[i][2]), mx * float(math.hypot(u[i][0], u[i][1])),
                             tuple(map(float, u[i]))))
        k += 1
    return out


def solve(anchors, points, cg, lengths, weight_kg: float, start: Pose | None = None) -> tuple[Pose, list[ChainLoad]]:
    pose = solve_pose(anchors, points, cg, lengths, start)
    return pose, chain_loads(anchors, pose, lengths, weight_kg)


def lengths_for_tilt(anchors, reference, tilt_deg: float, low_azimuth_deg: float) -> list[float]:
    """Largo de cada cadena para dejar el marco inclinado `tilt_deg` con el lado bajo hacia `low_azimuth_deg`.

    reference: los enganches del marco en el mundo, con el marco en su pose de referencia (N, 3). El marco gira
    alrededor del centro de sus enganches, que no cambia de lugar: con 3 motores a 120° lo que sube uno lo bajan
    los otros. Es geometría pura: la pose real se obtiene después con solve_pose (puede correrse, porque las
    cadenas dejan de estar a plomo).
    """
    anchors, world = np.asarray(anchors, float), np.asarray(reference, float)
    az = math.radians(low_azimuth_deg)
    axis = np.array([-math.sin(az), math.cos(az), 0.0])  # eje horizontal de giro, perpendicular al lado bajo
    mid = world.mean(0)
    moved = (world - mid) @ _rotation(axis * math.radians(tilt_deg)).T + mid
    return [float(v) for v in np.linalg.norm(anchors - moved, axis=1)]


def lengths_for_hinge(anchors, reference, fixed: list[int], tilt_deg: float) -> list[float]:
    """Largo de cada cadena para girar el marco `tilt_deg` alrededor de la línea de los enganches `fixed`.

    Los enganches `fixed` (índices; al menos dos, alineados) no se mueven y sus cadenas conservan el largo de la
    referencia; los demás bajan. reference: como en lengths_for_tilt.
    """
    anchors, world = np.asarray(anchors, float), np.asarray(reference, float)
    a, b = world[fixed[0]], world[fixed[-1]]
    axis = (b - a) / np.linalg.norm(b - a)
    rest = [i for i in range(len(world)) if i not in fixed]
    best = None
    for sign in (1.0, -1.0):  # el sentido que baja a los demás enganches
        moved = (world - a) @ _rotation(axis * sign * math.radians(tilt_deg)).T + a
        if best is None or moved[rest, 2].mean() < best[rest, 2].mean():
            best = moved
    lengths = np.linalg.norm(anchors - best, axis=1)
    lengths[fixed] = np.linalg.norm(anchors - world, axis=1)[fixed]
    return [float(v) for v in lengths]
