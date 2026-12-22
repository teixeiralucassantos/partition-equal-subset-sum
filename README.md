# partition-equal-subset-sum

Deciding whether a list of numbers can be split into two subsets
with equal sums, built entirely from scratch via subset-sum
dynamic programming using a bitset for O(n * sum / 64) practical
performance.

## Decisions worth knowing

- **An odd total sum rules out any equal split immediately**,
  before any subset search even starts - two equal integer sums
  always add up to an even total, so an odd total is an instant
  "no."
- **Reachable sums are tracked as a single Python integer used as
  a bitset**, where bit `s` being set means "sum `s` is reachable
  using some subset of the numbers processed so far." Folding in
  number `n` is a single `reachable | (reachable << n)` - OR-ing
  the bitset with itself shifted left by `n` makes every
  previously-reachable sum `s` also mark `s + n` as reachable, in
  one operation instead of looping over an explicit boolean array.
- **The bitset is masked down to `target + 1` bits after every
  step** (`& mask`), since any bit beyond the target sum is
  irrelevant to the question being asked and would only grow the
  integer (and the cost of operating on it) without end.

## Usage

```python
from partition_equal_subset_sum import can_partition

can_partition([1, 5, 11, 5])  # True  (11 and 11)
can_partition([1, 2, 3, 5])   # False
```

## Tests

`pytest` (8 tests) plus an end-to-end demo: a shipping-weight
truck-splitting scenario, the classic textbook examples, the odd-
sum short-circuit, degenerate cases, and 150 random lists matched
against a brute-force exhaustive subset search.

- `test_many_random_lists_match_an_exhaustive_subset_search` is
  the strongest available correctness check - confirming the
  bitset's "OR with a left shift" trick correctly tracks every
  reachable partial sum, not just some of them.
- One test in this project's own history had a genuine authoring
  mistake, not a library bug: an early version of the odd-sum test
  used `[1, 2, 3]`, which actually sums to 6 (even) - caught
  immediately by the test itself failing, and fixed by switching to
  `[1, 2, 4]` (which correctly sums to 7, odd).

## Known limitations

- This only decides *whether* an equal partition exists, not what
  the actual two subsets are; reconstructing one would need
  tracking parent pointers or predecessor sums alongside the
  bitset, which this implementation does not do.
- Negative numbers are not supported, since the bitset's bit
  positions correspond directly to non-negative sums.
