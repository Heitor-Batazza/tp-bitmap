"""Naive skyline by pairwise comparison (MAX case).

Used only to check the Bitmap algorithm.
A point q stays in the skyline if no other point dominates it.
"""


def dominates(p, q):
    """Return True if p dominates q: >= in every dimension and > in at least one."""
    better_or_equal = True
    strictly_better = False

    for value_p, value_q in zip(p, q):
        if value_p < value_q:
            better_or_equal = False
            break
        if value_p > value_q:
            strictly_better = True

    return better_or_equal and strictly_better


def naive_skyline(points):
    """Return the points that nobody dominates, in reading order."""
    result = []
    for point_id, coordinates in points:
        dominated = False
        for other_id, other_coordinates in points:
            if other_id == point_id:
                continue
            if dominates(other_coordinates, coordinates):
                dominated = True
                break
        if not dominated:
            result.append((point_id, coordinates))
    return result
