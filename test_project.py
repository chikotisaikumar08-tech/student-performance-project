import numpy as np
import pandas as pd
import pytest
from io import BytesIO

from data import generate_data, validate_data, load_csv
from algebra import (
    determinant, cofactor_3x3, inverse_adjoint_3x3, inverse_gauss_jordan,
    gaussian_elimination, gauss_jordan, lu_pivot, iterative_solve,
    jacobi_eigen, char_poly_faddeev, rref, svd_from_eigen, LinearAlgebraError,
)
from equations import polynomial_from_roots, sequence_type, reciprocal_consistency


def test_data_generation_and_validation():
    df = generate_data()
    assert len(df) == 200
    assert validate_data(df) is None


def test_bad_csv_and_zero_pivot():
    bad = generate_data().drop(columns=["cgpa"])
    assert "Missing required columns" in validate_data(bad)
    with pytest.raises(LinearAlgebraError):
        gaussian_elimination(np.array([[0., 1.], [0., 2.]]), np.array([1., 2.]))


def test_singular_matrix():
    a = np.ones((3, 3))
    assert determinant(a) == pytest.approx(0)
    with pytest.raises(LinearAlgebraError):
        inverse_gauss_jordan(a)


def test_determinant_and_inverses_against_numpy():
    a = np.array([[4., 1., 2.], [0., 3., 1.], [2., 1., 5.]])
    assert determinant(a) == pytest.approx(np.linalg.det(a))
    assert cofactor_3x3(a) == pytest.approx(np.linalg.det(a))
    assert np.allclose(inverse_adjoint_3x3(a), np.linalg.inv(a))
    assert np.allclose(inverse_gauss_jordan(a), np.linalg.inv(a))


def test_solvers_against_numpy():
    a = np.array([[4., 1.], [2., 3.]])
    b = np.array([1., 2.])
    expected = np.linalg.solve(a, b)
    assert np.allclose(gaussian_elimination(a, b), expected)
    assert np.allclose(gauss_jordan(a, b), expected)
    assert np.allclose(lu_pivot(a, b), expected)


def test_iterative_divergence_and_convergence():
    a = np.array([[4., 1.], [2., 3.]])
    b = np.array([1., 2.])
    x, iterations, status = iterative_solve(a, b)
    assert status == "Converged"
    assert np.allclose(a @ x, b, atol=1e-5)
    x, iterations, status = iterative_solve(np.array([[1., 2.], [3., 4.]]), b)
    assert status in ("Diverged safely", "Did not converge")


def test_eigen_characteristic_and_svd():
    c = np.array([[1., .2, .1], [.2, 1., .3], [.1, .3, 1.]])
    vals, vecs = jacobi_eigen(c)
    assert np.allclose(c @ vecs, vecs @ np.diag(vals), atol=1e-7)
    coeff = char_poly_faddeev(c)
    assert np.allclose(np.poly(vals), coeff)
    z = np.random.default_rng(1).normal(size=(20, 3))
    u, s, v = svd_from_eigen(z)
    assert np.allclose(z, (u*s)@v.T, atol=1e-8)


def test_jacobi_eigenvalues_match_numpy():
    c = np.array([[1., .1005071894], [.1005071894, 1.]])
    vals, vecs = jacobi_eigen(c)
    assert np.allclose(np.sort(vals), np.linalg.eigvalsh(c))
    assert np.allclose(c @ vecs, vecs @ np.diag(vals))


def test_rref_and_equations():
    r, pivots = rref(np.array([[1., 2., 3.], [2., 4., 6.]]))
    assert pivots == [0]
    roots = np.array([2., 3., 4.])
    assert np.allclose(polynomial_from_roots(roots), [1., -9., 26., -24.])
    assert sequence_type(np.array([2., 4., 6.])) == "AP"


def test_reciprocal_zero_marks():
    with pytest.raises(ValueError):
        reciprocal_consistency(0, 20, 30)


def test_reciprocal_roots_and_coefficients():
    x, y, k1, k2, coeff, roots = reciprocal_consistency(20, 40, 80)
    assert np.allclose(np.sort_complex(np.real_if_close(roots)), np.sort_complex([x, 1/x, y, 1/y]))
    assert np.max(np.abs(np.polyval(coeff, np.sort_complex(roots)))) < 1e-8


def test_validation_rejects_bad_csv_cases():
    df = generate_data()
    for bad_df, text in [
        (df.drop(columns=["cgpa"]), "Missing required"),
        (df.head(3), "at least 10"),
        (df.assign(internal1=["bad"]*len(df)), "Text"),
        (df.assign(attendance_pct=101), "between"),
        (df.assign(student_id=1), "Duplicate"),
        (df.assign(study_hours=5), "Constant"),
    ]:
        assert text in validate_data(bad_df)
    with pytest.raises(ValueError, match="empty"):
        load_csv(BytesIO(b""))
