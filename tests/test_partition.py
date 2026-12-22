import random
from itertools import combinations

from partition_equal_subset_sum import can_partition


def _brute_force(nums):
    total = sum(nums)
    if total % 2 != 0:
        return False
    target = total // 2
    n = len(nums)
    for size in range(n + 1):
        for combo in combinations(range(n), size):
            if sum(nums[i] for i in combo) == target:
                return True
    return False


class TestKnownExamples:
    def test_a_classic_partitionable_example(self):
        assert can_partition([1, 5, 11, 5]) is True

    def test_a_classic_non_partitionable_example(self):
        assert can_partition([1, 2, 3, 5]) is False

    def test_an_odd_total_sum_is_immediately_impossible(self):
        assert can_partition([1, 2, 4]) is False

    def test_an_empty_list_partitions_trivially(self):
        assert can_partition([]) is True

    def test_zeros_always_partition(self):
        assert can_partition([0, 0]) is True

    def test_a_single_nonzero_element_cannot_partition(self):
        assert can_partition([1]) is False

    def test_two_equal_elements_partition(self):
        assert can_partition([2, 2]) is True


class TestRandomStressAgainstBruteForce:
    def test_many_random_lists_match_an_exhaustive_subset_search(self):
        """The core correctness property: the bitset-based subset-
        sum reachability check must match a brute-force search over
        every possible subset - confirming the "OR with a left
        shift" bit trick correctly tracks every reachable partial
        sum, not just some of them."""
        rng = random.Random(1)
        for _ in range(150):
            nums = [rng.randint(0, 10) for _ in range(rng.randint(0, 10))]
            assert can_partition(nums) == _brute_force(nums)
