"""Run Bitmap and naive skylines on every table in data/tests/.

For each file, print SAME if both methods return the same set, otherwise DIFF.
At the end, print the total time of each method.
"""

import sys
import time
from pathlib import Path

from bitmap import bitmap_skyline
from naive import naive_skyline
from reader import read_points

ROOT = Path(__file__).resolve().parent
TEST_DIR = ROOT / "data" / "tests"


def ids_of(points):
    return {point_id for point_id, _coordinates in points}


def list_test_files():
    return sorted(path for path in TEST_DIR.glob("*.txt") if path.is_file())


def load_datasets(files):
    datasets = []
    for path in files:
        d, points = read_points(path)
        datasets.append((path.name, d, points))
    return datasets


def main():
    files = list_test_files()
    if not files:
        print(f"No .txt files found in {TEST_DIR}", file=sys.stderr)
        sys.exit(1)

    try:
        datasets = load_datasets(files)
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        sys.exit(1)

    bitmap_results = {}
    start = time.perf_counter()
    for name, d, points in datasets:
        bitmap_results[name] = ids_of(bitmap_skyline(d, points))
    bitmap_time = time.perf_counter() - start

    naive_results = {}
    start = time.perf_counter()
    for name, _d, points in datasets:
        naive_results[name] = ids_of(naive_skyline(points))
    naive_time = time.perf_counter() - start

    for name, _d, points in datasets:
        bitmap_ids = bitmap_results[name]
        naive_ids = naive_results[name]
        if bitmap_ids == naive_ids:
            print(
                f"SAME  {name}: {len(points)} points, skyline size {len(bitmap_ids)}"
            )
        else:
            print(
                f"DIFF  {name}: {len(points)} points, "
                f"Bitmap skyline size {len(bitmap_ids)}, "
                f"Naive skyline size {len(naive_ids)}"
            )

    print()
    print(f"Bitmap total time: {bitmap_time:.6f} s")
    print(f"Naive total time:  {naive_time:.6f} s")


if __name__ == "__main__":
    main()
