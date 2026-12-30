"""Simple implementations of linear algebra modules 1-6 and 10."""

import numpy as np

class LinearAlgebraError(ValueError):
    pass


def vector_norm(vector):
    return np.sqrt(np.sum(np.asarray(vector, float)**2))


# Formula: vector mean = (1/m) * sum of student vectors.
def vector_summary(X):
    return X.mean(axis=0), X.sum(axis=0)


# Formula: percentage = scalar multiplication (1/100) * raw mark vector.
def marks_percentage(marks):
    return np.asarray(marks) * 1.0


def field_axioms_check(a, b, c, tol=1e-10):
    return {
        "addition_commutative": np.allclose(a + b, b + a, atol=tol),
        "addition_associative": np.allclose((a + b) + c, a + (b + c), atol=tol),
        "scalar_distributive": np.allclose(2 * (a + b), 2*a + 2*b, atol=tol),
        "multiplicative_identity": np.allclose(1 * a, a, atol=tol),
    }


def rref(A, tol=1e-10):
    """Find reduced row-echelon form."""
    R = np.asarray(A, dtype=float).copy()
    rows, cols = R.shape
    pivot_row = 0
    pivots = []
    for col in range(cols):
        if pivot_row >= rows:
            break
        best = pivot_row + int(np.argmax(np.abs(R[pivot_row:, col])))
        if abs(R[best, col]) < tol:
            continue
        R[[pivot_row, best]] = R[[best, pivot_row]]
        R[pivot_row] /= R[pivot_row, col]
        for i in range(rows):
            if i != pivot_row:
                R[i] -= R[i, col] * R[pivot_row]
        pivots.append(col)
        pivot_row += 1
    return R, pivots


def basis_and_dimension(A):
    R, pivots = rref(A)
    independent = np.asarray(A)[:, pivots]
    return R, pivots, independent, len(pivots)


def determinant(A):
    """Determinant using row operations."""
    M = np.asarray(A, dtype=float).copy()
    n = len(M)
    det = 1.0
    for i in range(n):
        pivot = i + int(np.argmax(np.abs(M[i:, i])))
        if abs(M[pivot, i]) < 1e-12:
            return 0.0
        if pivot != i:
            M[[i, pivot]] = M[[pivot, i]]
            det *= -1
        det *= M[i, i]
        for j in range(i + 1, n):
            factor = M[j, i] / M[i, i]
            M[j, i:] -= factor * M[i, i:]
    return det


def cofactor_3x3(A):
    """Determinant using cofactor expansion on a 3x3 matrix."""
    a = np.asarray(A)
    return (a[0, 0]*(a[1, 1]*a[2, 2]-a[1, 2]*a[2, 1])
            - a[0, 1]*(a[1, 0]*a[2, 2]-a[1, 2]*a[2, 0])
            + a[0, 2]*(a[1, 0]*a[2, 1]-a[1, 1]*a[2, 0]))


def inverse_adjoint_3x3(A):
    """Inverse of a 3x3 matrix using its adjugate."""
    a = np.asarray(A, dtype=float)
    det = cofactor_3x3(a)
    if abs(det) < 1e-12:
        raise LinearAlgebraError("Matrix is singular.")
    cof = np.empty((3, 3))
    for i in range(3):
        for j in range(3):
            minor = np.delete(np.delete(a, i, axis=0), j, axis=1)
            cof[i, j] = (-1)**(i+j) * determinant(minor)
    return cof.T / det


def inverse_gauss_jordan(A):
    """Inverse using Gauss-Jordan elimination."""
    a = np.asarray(A, dtype=float)
    aug = np.column_stack([a.copy(), np.eye(len(a))])
    n = len(a)
    for i in range(n):
        pivot = i + int(np.argmax(np.abs(aug[i:, i])))
        if abs(aug[pivot, i]) < 1e-12:
            raise LinearAlgebraError("Matrix is singular.")
        aug[[i, pivot]] = aug[[pivot, i]]
        aug[i] /= aug[i, i]
        for j in range(n):
            if j != i:
                aug[j] -= aug[j, i] * aug[i]
    return aug[:, n:]


def scaling_matrix(n):
    return np.eye(n)


def centering_matrix(m):
    return np.eye(m) - np.ones((m, m)) / m


def range_null_basis(A):
    """Return range and null-space bases from RREF."""
    R, pivots = rref(A)
    rank = len(pivots)
    free = [j for j in range(A.shape[1]) if j not in pivots]
    null = []
    for f in free:
        v = np.zeros(A.shape[1])
        v[f] = 1
        for i, p in enumerate(pivots):
            v[p] = -R[i, f]
        null.append(v)
    return np.asarray(A)[:, pivots], np.asarray(null).T if null else np.empty((A.shape[1], 0)), rank


def gaussian_elimination(A, b):
    """Gaussian elimination with partial pivoting."""
    aug = np.column_stack([np.asarray(A, dtype=float), np.asarray(b, dtype=float)])
    n = len(aug)
    for i in range(n):
        pivot = i + int(np.argmax(np.abs(aug[i:, i])))
        if abs(aug[pivot, i]) < 1e-12:
            raise LinearAlgebraError("Zero pivot.")
        aug[[i, pivot]] = aug[[pivot, i]]
        for j in range(i + 1, n):
            factor = aug[j, i] / aug[i, i]
            aug[j, i:] -= factor * aug[i, i:]
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (aug[i, -1] - aug[i, i+1:n] @ x[i+1:n]) / aug[i, i]
    return x


def gauss_jordan(A, b):
    aug = np.column_stack([np.asarray(A, dtype=float), np.asarray(b, dtype=float)])
    n = len(aug)
    for i in range(n):
        pivot = i + int(np.argmax(np.abs(aug[i:, i])))
        if abs(aug[pivot, i]) < 1e-12:
            raise LinearAlgebraError("Zero pivot.")
        aug[[i, pivot]] = aug[[pivot, i]]
        aug[i] /= aug[i, i]
        for j in range(n):
            if j != i:
                aug[j] -= aug[j, i] * aug[i]
    return aug[:, -1]


def lu_pivot(A, b):
    """LU decomposition with pivoting."""
    a = np.asarray(A, dtype=float).copy()
    n = len(a)
    L = np.eye(n)
    P = np.eye(n)
    for k in range(n):
        p = k + int(np.argmax(np.abs(a[k:, k])))
        if abs(a[p, k]) < 1e-12:
            raise LinearAlgebraError("Zero pivot.")
        if p != k:
            a[[k, p]] = a[[p, k]]
            L[[k, p], :k] = L[[p, k], :k]
            P[[k, p]] = P[[p, k]]
        for i in range(k + 1, n):
            L[i, k] = a[i, k] / a[k, k]
            a[i, k:] -= L[i, k] * a[k, k:]
    U = np.triu(a)
    pb = P @ b
    y = np.zeros(n)
    for i in range(n):
        y[i] = pb[i] - L[i, :i] @ y[:i]
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - U[i, i+1:] @ x[i+1:]) / U[i, i]
    return x


def iterative_solve(A, b, method="jacobi", tol=1e-8, max_iter=1000):
    """Jacobi or Gauss-Seidel with a safe divergence stop."""
    a, b = np.asarray(A, float), np.asarray(b, float)
    x = np.zeros(len(b))
    D = np.diag(a)
    if np.any(np.abs(D) < 1e-12):
        return x, 0, "Zero diagonal"
    for k in range(max_iter):
        old = x.copy()
        if method == "jacobi":
            x = (b - (a @ old - D * old)) / D
        else:
            for i in range(len(b)):
                x[i] = (b[i] - a[i, :i] @ x[:i] - a[i, i+1:] @ old[i+1:]) / a[i, i]
        residual = vector_norm(a @ x - b)
        if residual < tol:
            return x, k + 1, "Converged"
        if not np.isfinite(residual) or residual > 1e12:
            return x, k + 1, "Diverged safely"
    return x, max_iter, "Did not converge"


def jacobi_eigen(C, tol=1e-10):
    """Eigenvalues and eigenvectors using Jacobi rotations."""
    A = np.asarray(C, dtype=float).copy()
    n = len(A)
    V = np.eye(n)
    for _ in range(100*n*n):
        p, q = np.unravel_index(np.argmax(np.abs(A - np.diag(np.diag(A)))), A.shape)
        if p == q:
            break
        if abs(A[p, q]) < tol:
            break
        tau = (A[q, q] - A[p, p]) / (2*A[p, q])
        t = np.sign(tau)/(abs(tau)+np.sqrt(1+tau*tau)) if tau != 0 else 1
        c = 1/np.sqrt(1+t*t)
        s = t*c
        app, aqq, apq = A[p,p], A[q,q], A[p,q]
        A[p,p], A[q,q] = app-t*apq, aqq+t*apq
        A[p,q] = A[q,p] = 0
        for i in range(n):
            if i not in (p, q):
                aip, aiq = A[i,p], A[i,q]
                A[i,p] = A[p,i] = c*aip-s*aiq
                A[i,q] = A[q,i] = s*aip+c*aiq
        V[:, [p,q]] = V[:, [p,q]] @ np.array([[c,s],[-s,c]])
    order = np.argsort(np.diag(A))[::-1]
    return np.diag(A)[order], V[:, order]


def char_poly_faddeev(C):
    """Characteristic polynomial coefficients using Faddeev-LeVerrier."""
    A = np.asarray(C, float)
    n = len(A)
    B = np.eye(n)
    coeff = [1.0]
    for k in range(1, n+1):
        B = A @ B
        c = -np.trace(B)/k
        coeff.append(c)
        B += c*np.eye(n)
    return np.asarray(coeff)


def svd_from_eigen(Z, tol=1e-10):
    """SVD-like decomposition from Z.T Z eigenvectors."""
    gram = Z.T @ Z
    vals, V = jacobi_eigen(gram)
    vals = np.maximum(vals, 0)
    sigma = np.sqrt(vals)
    U = np.zeros((Z.shape[0], len(vals)))
    for i, s in enumerate(sigma):
        if s > tol:
            U[:, i] = Z @ V[:, i] / s
    return U, sigma, V

