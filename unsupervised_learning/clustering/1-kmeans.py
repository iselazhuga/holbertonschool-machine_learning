#!/usr/bin/env python3
"""Performs K-means clustering on a dataset"""
import numpy as np


def kmeans(X, k, iterations=1000):
    """Performs K-means on a dataset.

    X is a numpy.ndarray of shape (n, d) containing the dataset
    k is a positive integer containing the number of clusters
    iterations is a positive integer containing the maximum number
    of iterations that should be performed
    Returns: C, clss, or None, None on failure
        C is a numpy.ndarray of shape (k, d) containing the centroid
        means for each cluster
        clss is a numpy.ndarray of shape (n,) containing the index of
        the cluster in C that each data point belongs to
    """
    if not isinstance(X, np.ndarray) or X.ndim != 2:
        return None, None
    if not isinstance(k, int) or k <= 0:
        return None, None
    if not isinstance(iterations, int) or iterations <= 0:
        return None, None

    low = np.min(X, axis=0)
    high = np.max(X, axis=0)
    C = np.random.uniform(low, high, size=(k, X.shape[1]))

    for _ in range(iterations):
        C_prev = np.copy(C)
        distances = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
        clss = np.argmin(distances, axis=1)
        for j in range(k):
            points = X[clss == j]
            if points.shape[0] == 0:
                C[j] = np.random.uniform(low, high)
            else:
                C[j] = points.mean(axis=0)
        if np.array_equal(C, C_prev):
            return C, clss

    distances = np.linalg.norm(X[:, np.newaxis] - C, axis=2)
    clss = np.argmin(distances, axis=1)
    return C, clss
