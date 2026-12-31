"""Bitmap skyline algorithm (MAX case).

After the bitmaps are built, each accepted point is printed immediately.
The skyline-list optimization from the paper is not used.

Usage:
  python3 skyline.py <file>
  python3 skyline.py <file> --check
"""

import argparse
import sys

from bitmap import bitmap_skyline
from naive import naive_skyline
from reader import read_points


def print_point(point_id, coordinates):
    values = " ".join(str(value) for value in coordinates)
    print(f"id {point_id}: {values}")


def parse_args():
    parser = argparse.ArgumentParser(
        description="Compute the skyline with the Bitmap algorithm (MAX)."
    )
    parser.add_argument("file", help="input text file")
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare the Bitmap result with the naive pairwise skyline",
    )
    return parser.parse_args()


def check_against_naive(points, bitmap_ids):
    naive_ids = {point_id for point_id, _coordinates in naive_skyline(points)}
    bitmap_set = set(bitmap_ids)

    print("Bitmap:", " ".join(str(i) for i in sorted(bitmap_set)) or "(empty)")
    print("Naive: ", " ".join(str(i) for i in sorted(naive_ids)) or "(empty)")

    if bitmap_set == naive_ids:
        print("OK: both algorithms returned the same set.")
        return 0

    only_bitmap = sorted(bitmap_set - naive_ids)
    only_naive = sorted(naive_ids - bitmap_set)
    print("ERROR: the sets differ.", file=sys.stderr)
    if only_bitmap:
        print("Only in Bitmap:", " ".join(str(i) for i in only_bitmap), file=sys.stderr)
    if only_naive:
        print("Only in naive: ", " ".join(str(i) for i in only_naive), file=sys.stderr)
    return 1


def main():
    args = parse_args()

    try:
        d, points = read_points(args.file)
    except FileNotFoundError:
        print(f"File not found: {args.file}", file=sys.stderr)
        sys.exit(1)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

    bitmap_ids = []
    for point_id, coordinates in bitmap_skyline(d, points):
        print_point(point_id, coordinates)
        bitmap_ids.append(point_id)

    if args.check:
        sys.exit(check_against_naive(points, bitmap_ids))


if __name__ == "__main__":
    main()
