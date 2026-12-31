"""Bitmap structure and skyline test for the MAX case.

1. Sort the distinct values of each dimension from largest to smallest.
2. Encode each value as bits.
3. Store the bit-slices.
4. Test each point with A, B and C.
"""


def distinct_values(d, points):
    """Return, for each dimension, the distinct values from largest to smallest."""
    distinct = []
    for dimension in range(d):
        values = {coordinates[dimension] for _, coordinates in points}
        distinct.append(sorted(values, reverse=True))
    return distinct


def ranks_by_dimension(distinct):
    """Map each value to its rank. Rank 1 is the best (largest) value."""
    ranks = []
    for values in distinct:
        ranks.append({value: index for index, value in enumerate(values, start=1)})
    return ranks


def encode_value(rank, count):
    """Encode a value: 0 on strictly better ranks, 1 from this rank to the worst."""
    return [0] * (rank - 1) + [1] * (count - rank + 1)


def build_bitmap(d, points):
    """Build distinct values, point codes and bit-slices.

    Each bit-slice is an integer: bit (id - 1) belongs to the point with that id.
    slices[dimension][rank] is the slice of that rank in that dimension.
    Rank numbering starts at 1.
    """
    distinct = distinct_values(d, points)
    ranks = ranks_by_dimension(distinct)

    codes = []
    for point_id, coordinates in points:
        point_code = []
        for dimension in range(d):
            value = coordinates[dimension]
            rank = ranks[dimension][value]
            point_code.append(encode_value(rank, len(distinct[dimension])))
        codes.append((point_id, coordinates, point_code))

    slices = []
    for dimension in range(d):
        count = len(distinct[dimension])
        dimension_slices = [0] * (count + 1)  # index 0 is unused
        for point_id, coordinates in points:
            rank = ranks[dimension][coordinates[dimension]]
            bit = 1 << (point_id - 1)
            # From the point rank down to the worst value, the bit is 1.
            for slice_rank in range(rank, count + 1):
                dimension_slices[slice_rank] |= bit
        slices.append(dimension_slices)

    return distinct, ranks, codes, slices


def bit_slice(slices, dimension, rank):
    """Return the slice of this rank. Missing rank 0 is treated as zero."""
    if rank < 1:
        return 0
    dimension_slices = slices[dimension]
    if rank >= len(dimension_slices):
        return 0
    return dimension_slices[rank]


def test_point(d, coordinates, ranks, slices):
    """Return True if the point belongs to the skyline.

    A: points at least as good as x in every dimension.
    B: points strictly better than x in at least one dimension.
    C: A AND B, that is, points that dominate x.
    If C is zero, x is in the skyline.
    """
    ranks_x = [ranks[dimension][coordinates[dimension]] for dimension in range(d)]

    slice_a = bit_slice(slices, 0, ranks_x[0])
    for dimension in range(1, d):
        slice_a &= bit_slice(slices, dimension, ranks_x[dimension])

    slice_b = bit_slice(slices, 0, ranks_x[0] - 1)
    for dimension in range(1, d):
        slice_b |= bit_slice(slices, dimension, ranks_x[dimension] - 1)

    slice_c = slice_a & slice_b
    return slice_c == 0


def bitmap_skyline(d, points):
    """Yield skyline points as soon as the Bitmap test accepts them."""
    _distinct, ranks, _codes, slices = build_bitmap(d, points)
    for point_id, coordinates in points:
        if test_point(d, coordinates, ranks, slices):
            yield point_id, coordinates
