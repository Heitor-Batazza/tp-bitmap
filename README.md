# TP Bitmap

Skyline computation with the Bitmap algorithm from Tan, Eng and Ooi (VLDB 2001).
In every dimension, a larger value is better (MAX).

## Run

```bash
python3 skyline.py data/figure1.txt
```

The program reads the file, builds the bitmaps, and prints each skyline point as soon as the test accepts it.

## Check

```bash
python3 skyline.py data/figure1.txt --check
```

`--check` compares the Bitmap result with a naive pairwise skyline. The order may differ; the set of ids must be the same.

## Tests

```bash
python3 tests.py
```

This reads every `.txt` file in `data/tests/`. For each table, it prints SAME if Bitmap and the naive method return the same skyline, otherwise DIFF, together with the number of points and the skyline size. At the end it prints the total time of each method. To add a case, drop a new `.txt` file in that folder.

## Input format

The first line contains `d`, the number of dimensions. Each following line contains `d` integers separated by spaces. Empty lines are ignored. A point id is its reading order, starting at 1.

Python 3, standard library only.
