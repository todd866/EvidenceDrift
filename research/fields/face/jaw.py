"""Small-deformation 3D frame. All geometry and loads are synthetic, in mm and N."""

from dataclasses import dataclass
from itertools import product
from math import pi

import numpy as np
from scipy.linalg import eigh


@dataclass(frozen=True)
class Shape:
    width: float = 100.0  # distance between mandibular angles
    projection: float = 6.0  # anterior offset from symphysis centre to contact
    reinforcement: float = 1.0  # radius multiplier at anterior segments


def geometry(shape):
    # x lateral, y anterior, z superior. Each joint to midline.
    half = np.array(
        [
            [54.0, 0, 45],
            [52, 4, 27],
            [shape.width / 2, 10, 0],
            [35, 40, 0],
            [24, 62, 0],
            [12, 76, 0],
            [0, 80, 0],
        ]
    )
    return np.vstack((half[:-1] * [-1, 1, 1], half[::-1]))


def element(delta, radius, young=14000.0, poisson=0.3):
    """Circular tube, inner radius 70% of outer. Local DOFs xyz, rx ry rz per end."""
    length = np.linalg.norm(delta)
    x = delta / length
    y = np.cross([0, 0, 1], x)
    if np.linalg.norm(y) < 1e-8:
        y = np.cross([0, 1, 0], x)
    y /= np.linalg.norm(y)
    rotation = np.kron(np.eye(4), np.stack((x, y, np.cross(x, y))))
    area = pi * radius**2 * (1 - 0.7**2)
    inertia = pi * radius**4 * (1 - 0.7**4) / 4
    k = np.zeros((12, 12))
    for j, rigidity in [(0, young * area), (3, young * inertia / (1 + poisson))]:
        k[np.ix_([j, j + 6], [j, j + 6])] = (
            rigidity / length * np.array([[1, -1], [-1, 1]])
        )
    for indices, sign in [([1, 5, 7, 11], 1), ([2, 4, 8, 10], -1)]:
        a, b = sign * 6 * length, length**2
        k[np.ix_(indices, indices)] = (
            young
            * inertia
            / length**3
            * np.array(
                [
                    [12, a, -12, a],
                    [a, 4 * b, -a, 2 * b],
                    [-12, -a, 12, -a],
                    [a, 2 * b, -a, 4 * b],
                ]
            )
        )
    return rotation, k, area, inertia


def assembly(shape, equal_volume, restraint):
    points = geometry(shape)
    segments = np.diff(points, axis=0)
    radii = np.array([5.0, 7, 8, 8, 8, 8] + [8.0, 8, 8, 8, 7, 5])
    lengths = np.linalg.norm(segments, axis=1)
    if equal_volume:
        target = np.linalg.norm(np.diff(geometry(Shape()), axis=0), axis=1) @ radii**2
    radii[4:8] *= shape.reinforcement
    if equal_volume:
        # Counterfactual allocation. Alternatively hold the two neck segments
        # fixed, so the body and ramus alone pay for reinforcement.
        if equal_volume == "spare_neck":
            target -= lengths[[0, -1]] @ radii[[0, -1]] ** 2
            radii[1:-1] *= np.sqrt(target / (lengths[1:-1] @ radii[1:-1] ** 2))
        else:
            radii *= np.sqrt(target / (lengths @ radii**2))
    stiffness = np.zeros((points.size * 2, points.size * 2))
    elements = []
    for i, (delta, radius) in enumerate(zip(segments, radii)):
        rot, k, area, inertia = element(delta, radius)
        block = slice(6 * i, 6 * i + 12)
        stiffness[block, block] += rot.T @ k @ rot
        elements.append((block, rot, k, area, inertia, radius))
    free = np.ones(len(stiffness), dtype=bool)
    free[:3] = free[-6:-3] = False
    if restraint == "fixed":
        free[3:6] = free[-3:] = False
    elif restraint == "spring":
        for j in (3, 4, 5, -3, -2, -1):
            stiffness[j, j] += 100000.0  # N mm per radian
    else:
        raise ValueError(restraint)
    return stiffness, free, elements, lengths @ radii**2 * pi * (1 - 0.7**2)


def problem(shape, case, equal_volume, restraint):
    k, free, elements, volume = assembly(shape, equal_volume, restraint)
    load = np.zeros(len(k))
    nodes = load.reshape(-1, 6)
    if case in ("molar", "premolar"):
        # Symmetric elevators. Both bite points provide vertical reactions.
        bite = 3 if case == "molar" else 4
        nodes[[2, -3], 2] = 50
        free.reshape(-1, 6)[[bite, -1 - bite], 2] = False
    else:
        direction = np.array(
            {
                "front": [0, -1, 0],
                "up": [0, -1, 0.5],
                "down": [0, -1, -0.5],
                "side": [0.5, -1, 0],
            }[case]
        )
        force = direction * (100 / np.linalg.norm(direction))
        nodes[6, :3] = force
        nodes[6, 3:] = np.cross([0, shape.projection, 0], force)
    return k, free, elements, volume, load


def solve(shape, case, equal_volume=False, restraint="spring"):
    k, free, elements, volume, load = problem(shape, case, equal_volume, restraint)
    displacement = np.zeros_like(load)
    displacement[free] = np.linalg.solve(k[np.ix_(free, free)], load[free])
    reaction = k @ displacement - load
    if case in ("molar", "premolar"):
        bite = 3 if case == "molar" else 4
        bite_reaction = reaction.reshape(-1, 6)[[bite, -1 - bite], 2].sum()
        if bite_reaction >= 0:
            raise ValueError("bite support would have to pull")
        scale = -100 / bite_reaction
        displacement *= scale
        load *= scale
        reaction *= scale
    np.testing.assert_allclose(reaction[free], 0, atol=1e-7)
    np.testing.assert_allclose(
        (load + reaction).reshape(-1, 6)[:, :3].sum(0), 0, atol=1e-7
    )
    return (
        stress_peaks(elements, displacement[:, None]),
        load @ displacement / 2,
        volume,
    )


def stress_peaks(elements, displacement):
    stresses = []
    for block, rot, local, area, inertia, radius in elements:
        ends = (local @ rot @ displacement[block]).reshape(2, 6, -1)
        # Extreme fibre normal stress. Shear and torsional stress excluded.
        stresses.append(
            np.max(
                abs(ends[:, 0]) / area
                + np.hypot(ends[:, 4], ends[:, 5]) * radius / inertia
            )
        )
    return np.array(stresses)


def mass_matrix(shape, elements):
    # Lump half of each tube at each end. Include rotary inertia of the section.
    # Density 1.8 g/cm³ = 1.8e-9 N s²/mm⁴.
    dofs = 6 * (len(elements) + 1)
    mass = np.zeros((dofs, dofs))
    lengths = np.linalg.norm(np.diff(geometry(shape), axis=0), axis=1)
    for length, (block, rot, _, area, inertia, _) in zip(lengths, elements):
        diagonal = [area] * 3 + [2 * inertia, inertia, inertia]
        mass[block, block] += (
            rot.T @ np.diag(diagonal * 2) @ rot * (1.8e-9 * length / 2)
        )
    return mass


def half_sine(omega, times, duration):
    """Undamped modal response to a unit half-sine via two shifted sine starts."""
    drive = pi / duration

    def start(t):
        # Difference quotient of sine, well-defined even at resonance.
        delta = omega - drive
        slope = np.cos((omega + drive) * t / 2) * t * np.sinc(delta * t / (2 * pi))
        return (np.sin(drive * t) - drive * slope) / (omega * (omega + drive))

    return start(times) + start(np.maximum(times - duration, 0))


def pulse(
    shape, case, equal_volume=False, restraint="spring", duration=0.005, samples=1201
):
    if case in ("molar", "premolar"):
        raise ValueError("bite loads use the static solution")
    k, free, elements, _, load = problem(shape, case, equal_volume, restraint)
    mass = mass_matrix(shape, elements)
    index = np.ix_(free, free)
    values, modes = eigh(k[index], mass[index])
    if values.min() <= 0:
        raise ValueError("unstable support")
    times = np.linspace(0, 3 * duration, samples)
    response = half_sine(np.sqrt(values[:, None]), times, duration)
    motion = np.zeros((len(k), samples))
    motion[free] = modes @ ((modes.T @ load[free])[:, None] * response)
    return stress_peaks(elements, motion)


def sweep(budgets=(False, True, "spare_neck")):
    for width, projection, reinforcement, volume, restraint, case in product(
        (90, 100, 110),
        (3, 6, 9),
        (1.0, 1.2),
        budgets,
        ("fixed", "spring"),
        ("front", "up", "down", "side", "molar", "premolar"),
    ):
        stress, energy, size = solve(
            Shape(width, projection, reinforcement), case, volume, restraint
        )
        yield {
            "width": width,
            "projection": projection,
            "reinforcement": reinforcement,
            "equal_volume": volume,
            "restraint": restraint,
            "case": case,
            "peak": max(stress),
            "neck": max(stress[0], stress[-1]),
            "anterior": max(stress[4:8]),
            "energy": energy,
            "volume": size,
        }
