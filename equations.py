"""Equation modules 7-9 using short, inspectable functions."""

import numpy as np


def simplify_surd(value):
    """Simplify sqrt(value) to a*sqrt(b), where possible."""
    value = float(value)
    a = 1
    b = int(round(value))
    for i in range(2, int(np.sqrt(b)) + 1):
        if b % (i*i) == 0:
            a *= i
            b //= i*i
    return a, b


def vector_norm(vector):
    return np.sqrt(np.sum(np.asarray(vector, float)**2))


def rationalized_unit(vector):
    length = vector_norm(vector)
    return vector / length if length else vector


def sequence_type(a, tol=1e-6):
    """Return AP, GP, HP or none for three values."""
    if abs((a[0] + a[2]) - 2*a[1]) < tol:
        return "AP"
    if abs(a[0]*a[2] - a[1]*a[1]) < tol and a[0] != 0:
        return "GP"
    if a[0] and a[1] and a[2] and abs(2/a[1] - 1/a[0] - 1/a[2]) < tol:
        return "HP"
    return "None"


# Formula: polynomial with roots r = (x-r1)(x-r2)(x-r3).
def polynomial_from_roots(roots):
    return np.poly(np.asarray(roots, float))


def next_ap_gp(roots, count=3):
    roots = np.asarray(roots, float)
    ap = roots[-1] + np.arange(1, count+1)*(roots[1]-roots[0])
    gp = roots[-1] * (roots[1]/roots[0])**np.arange(1, count+1) if roots[0] else np.zeros(count)
    return ap, gp


def reciprocal_consistency(internal1, internal2, assignment):
    """Build k1 and k2 for the reciprocal quartic."""
    if min(internal1, internal2, assignment) == 0:
        raise ValueError("Marks must be non-zero for reciprocal equations.")
    x, y = internal2/internal1, assignment/internal2
    k1, k2 = x + 1/x, y + 1/y
    coeff = np.polymul(np.array([1, -k1, 1]), np.array([1, -k2, 1]))
    roots = []
    for k in (k1, k2):
        discriminant = max(0.0, k*k - 4)
        roots.extend([(k + np.sqrt(discriminant))/2, (k - np.sqrt(discriminant))/2])
    return x, y, k1, k2, coeff, np.asarray(roots)


def reciprocal_solve(k1, k2):
    """Solve t^2-k*t+1=0 after z+1/z=t."""
    roots = []
    for k in (k1, k2):
        discriminant = max(0.0, k*k - 4)
        roots.extend([(k + np.sqrt(discriminant))/2, (k - np.sqrt(discriminant))/2])
    return np.asarray(roots)
