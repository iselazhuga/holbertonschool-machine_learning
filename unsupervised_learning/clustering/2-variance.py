#!/usr/bin/env python3
"""Calculates the total intra-cluster variance for a data set"""
import numpy as np


def variance(X, C):
    """Calculates the total intra-cluster variance for a data set.

    X is a numpy.ndarray of shape (n, d) containing the data set
    C is a numpy.ndarray of shape (k, d) containing the centroid
    means for each cluster
    Returns: var, or None on failure
        var is the total variance
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None
    if not isinstance(C, np.ndarray) or C.ndim != 2:
        return None
    if X.shape[1] != C.shape[1]:
        return None
    distances = np.sum((X[:, np.newaxis] - C) ** 2, axis=2)
    return np.sum(np.min(distances, axis=1))
