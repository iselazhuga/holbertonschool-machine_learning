#!/usr/bin/env python3
"""Calculates the probability density function of a Gaussian"""
import numpy as np


def pdf(X, m, S):
    """Calculates the probability density function of a Gaussian
    distribution.

    X is a numpy.ndarray of shape (n, d) containing the data points
    whose PDF should be evaluated
    m is a numpy.ndarray of shape (d,) containing the mean of the
    distribution
    S is a numpy.ndarray of shape (d, d) containing the covariance of
    the distribution
    Returns: P, or None on failure
        P is a numpy.ndarray of shape (n,) containing the PDF values
        for each data point
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    d = X.shape[1]
    if not isinstance(m, np.ndarray) or m.shape != (d,):
        return None
    if not isinstance(S, np.ndarray) or S.shape != (d, d):
        return None
    det = np.linalg.det(S)
    if det <= 0:
        return None
    inv = np.linalg.inv(S)
    diff = X - m
    exponent = -0.5 * np.sum(diff @ inv * diff, axis=1)
    coef = 1 / np.sqrt(((2 * np.pi) ** d) * det)
    P = coef * np.exp(exponent)
    return np.maximum(P, 1e-300)
