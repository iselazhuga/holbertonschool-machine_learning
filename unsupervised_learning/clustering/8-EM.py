#!/usr/bin/env python3
"""Performs the expectation maximization for a GMM"""
import numpy as np
initialize = __import__('4-initialize').initialize
expectation = __import__('6-expectation').expectation
maximization = __import__('7-maximization').maximization


def expectation_maximization(X, k, iterations=1000, tol=1e-5,
                             verbose=False):
    """Performs the expectation maximization for a GMM.

    X is a numpy.ndarray of shape (n, d) containing the data set
    k is a positive integer containing the number of clusters
    iterations is a positive integer containing the maximum number of
    iterations for the algorithm
    tol is a non-negative float containing tolerance of the log
    likelihood, used to determine early stopping
    verbose is a boolean that determines if you should print
    information about the algorithm
    Returns: pi, m, S, g, l, or None, None, None, None, None on failure
        pi is a numpy.ndarray of shape (k,) containing the priors for
        each cluster
        m is a numpy.ndarray of shape (k, d) containing the centroid
        means for each cluster
        S is a numpy.ndarray of shape (k, d, d) containing the
        covariance matrices for each cluster
        g is a numpy.ndarray of shape (k, n) containing the
        probabilities for each data point in each cluster
        l is the log likelihood of the model
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None, None, None, None
    if not isinstance(k, int) or k <= 0:
        return None, None, None, None, None
    if not isinstance(iterations, int) or iterations <= 0:
        return None, None, None, None, None
    if not isinstance(tol, (int, float)) or tol < 0:
        return None, None, None, None, None
    if not isinstance(verbose, bool):
        return None, None, None, None, None

    pi, m, S = initialize(X, k)
    if pi is None:
        return None, None, None, None, None
    g, log_l = expectation(X, pi, m, S)
    if g is None:
        return None, None, None, None, None
    i = 0
    for i in range(iterations):
        if verbose and i % 10 == 0:
            print('Log Likelihood after {} iterations: {}'.format(
                i, log_l.round(5)))
        pi, m, S = maximization(X, g)
        if pi is None:
            return None, None, None, None, None
        prev_l = log_l
        g, log_l = expectation(X, pi, m, S)
        if g is None:
            return None, None, None, None, None
        if abs(log_l - prev_l) <= tol:
            break
    if verbose:
        print('Log Likelihood after {} iterations: {}'.format(
            i + 1, log_l.round(5)))
    return pi, m, S, g, log_l
