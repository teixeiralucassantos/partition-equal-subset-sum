"""Deciding whether a list of numbers can be split into two
subsets with equal sums, built from scratch via subset-sum dynamic
programming: an odd total sum rules it out immediately, and
otherwise the question reduces to "does some subset sum to exactly
half the total?" - a classic 0/1 knapsack-style reachability
problem solved with a boolean bitset instead of an array of
booleans, each bit representing one reachable sum."""

from __future__ import annotations

__all__ = ["can_partition"]


def can_partition(nums: list[int]) -> bool:
    """Returns whether `nums` can be split into two subsets with
    equal sums.

    If the total sum is odd, no equal split is possible at all -
    two equal integer subset sums would have to add up to an even
    number. Otherwise, the question becomes whether some subset of
    `nums` sums to exactly half the total; this is tracked as a
    Python integer used as a bitset, where bit `s` being set means
    "sum `s` is reachable using some subset of the numbers
    processed so far." Each number `n` is folded in by OR-ing the
    current bitset with itself shifted left by `n` - every
    previously-reachable sum `s` makes `s + n` reachable too, by
    including this new number in that subset - which updates every
    reachable sum in one bitwise operation instead of looping over
    an explicit array of booleans one by one.
    """
    total = sum(nums)
    if total % 2 != 0:
        return False

    target = total // 2
    reachable = 1  # bit 0 set: sum 0 is always reachable (the empty subset)
    mask = (1 << (target + 1)) - 1

    for n in nums:
        reachable = (reachable | (reachable << n)) & mask
        if (reachable >> target) & 1:
            return True

    return bool((reachable >> target) & 1)
