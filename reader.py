"""Read integer points from a text file.

File format:
  - first non-empty line: d, the number of dimensions
  - each following line: d integers separated by spaces
  - empty lines are ignored

A point id is its reading order, starting at 1.
"""


def read_points(path):
    """Return (d, list of (id, coordinates))."""
    with open(path, encoding="utf-8") as input_file:
        lines = input_file.readlines()

    d = None
    points = []
    next_id = 1

    for line_number, line in enumerate(lines, start=1):
        text = line.strip()
        if not text:
            continue

        tokens = text.split()
        try:
            values = [int(token) for token in tokens]
        except ValueError as error:
            raise ValueError(
                f"line {line_number}: only integers are allowed"
            ) from error

        if d is None:
            if len(values) != 1:
                raise ValueError(
                    "the first line must contain only d, the number of dimensions"
                )
            d = values[0]
            if d < 1:
                raise ValueError("d must be a positive integer")
            continue

        if len(values) != d:
            raise ValueError(
                f"line {line_number}: expected {d} values, found {len(values)}"
            )

        points.append((next_id, values))
        next_id += 1

    if d is None:
        raise ValueError("empty file: missing the dimension line")

    return d, points
