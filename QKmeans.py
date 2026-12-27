"""Cluster real one-qubit states using exact state fidelity."""
from cmath import phase
from math import cos, sin, isfinite, pi
from statistics import mean


def fidelity(a, b):
    # Squared inner product of (cos(theta/2), sin(theta/2)) states.
    return cos((a - b) / 2) ** 2


def cluster(angles, k, max_iterations=100):
    """Return labels and centroid angles for rotations in [0, pi]."""
    points = list(angles)
    if not all(isfinite(x) and 0 <= x <= pi for x in points):
        raise ValueError("Expected finite angles in [0, pi].")
    if not 1 <= k <= len(set(points)):
        raise ValueError("k must be between one and the number of distinct angles.")

    centers = [min(points)]
    while len(centers) < k:
        centers.append(max(points, key=lambda x: min(abs(x - c) for c in centers)))

    previous = None
    for _ in range(max_iterations):
        labels = [max(range(k), key=lambda i: fidelity(x, centers[i])) for x in points]
        if labels == previous:
            return labels, centers
        previous = labels
        for i in range(k):
            group = [x for x, label in zip(points, labels) if label == i]
            if group:
                # The circular mean maximizes total fidelity within this group.
                centers[i] = phase(complex(mean(map(cos, group)), mean(map(sin, group))))
    raise RuntimeError("No convergence within the iteration limit.")


def main():
    sample = [0.1, 0.2, 0.3, 2.6, 2.7, 2.8]
    labels, centers = cluster(sample, 2)
    for i, center in enumerate(centers):
        members = [x for x, label in zip(sample, labels) if label == i]
        print(f"Cluster {i + 1} | center {center:.3f} rad | members {members}")


if __name__ == "__main__":
    main()
