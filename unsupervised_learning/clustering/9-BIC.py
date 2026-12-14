#!/usr/bin/env python3
"""Finds the best number of clusters for a GMM using the BIC"""
import numpy as np
expectation_maximization = __import__('8-EM').expectation_maximization


def BIC(X, kmin=1, kmax=None, iterations=1000, tol=1e-5, verbose=False):
    """Finds the best number of clusters for a GMM using the Bayesian
    Information Criterion.

    X is a numpy.ndarray of shape (n, d) containing the data set
    kmin is a positive integer containing the minimum number of
    clusters to check for (inclusive)
    kmax is a positive integer containing the maximum number of
    clusters to check for (inclusive)
    iterations is a positive integer containing the maximum number of
    iterations for the EM algorithm
    tol is a non-negative float containing the tolerance for the EM
    algorithm
    verbose is a boolean that determines if the EM algorithm should
    print information to the standard output
    Returns: best_k, best_result, l, b, or None, None, None, None on
    failure
        best_k is the best value for k based on its BIC
        best_result is tuple containing pi, m, S
        l is a numpy.ndarray of shape (kmax - kmin + 1) containing the
        log likelihood for each cluster size tested
        b is a numpy.ndarray of shape (kmax - kmin + 1) containing the
        BIC value for each cluster size tested
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None, None
    n, d = X.shape
    if kmax is None:
        kmax = n
    if not isinstance(kmin, int) or kmin <= 0:
        return None, None, None, None
    if not isinstance(kmax, int) or kmax <= 0 or kmax <= kmin:
        return None, None, None, None
    if not isinstance(iterations, int) or iterations <= 0:
        return None, None, None, None
    if not isinstance(tol, (int, float)) or tol < 0:
        return None, None, None, None
    if not isinstance(verbose, bool):
        return None, None, None, None

    log_ls = []
    bics = []
    results = []
    for k in range(kmin, kmax + 1):
        pi, m, S, _, log_l = expectation_maximization(
            X, k, iterations, tol, verbose)
        if pi is None:
            return None, None, None, None
        p = (k - 1) + k * d + k * d * (d + 1) / 2
        results.append((pi, m, S))
        log_ls.append(log_l)
        bics.append(p * np.log(n) - 2 * log_l)

    log_ls = np.array(log_ls)
    bics = np.array(bics)
    best = np.argmin(bics)
    return kmin + best, results[best], log_ls, bics
