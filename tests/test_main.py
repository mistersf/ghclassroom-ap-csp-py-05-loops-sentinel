from src.main import sum_until_sentinel, first_index_of, count_positives

def test_sum_until_sentinel():
    assert sum_until_sentinel([3, 5, 2, 0, 999], 0) == 10
    assert sum_until_sentinel([1, 2, 3], 0) == 6
    assert sum_until_sentinel([], 0) == 0

def test_first_index_of():
    assert first_index_of([4, 7, 7], 7) == 1
    assert first_index_of([1, 2, 3], 9) == -1
    assert first_index_of([], 1) == -1

def test_count_positives():
    assert count_positives([1, -2, 3, 0]) == 2
    assert count_positives([-1, -2]) == 0
