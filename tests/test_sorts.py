import pytest
from src.sorts import heap_sort, quick_sort, radix_sort, bubble_sort, bucket_sort, counting_sort
from src.generation_test_cases import nearly_sorted, rand_float_array, rand_int_array, reverse_sorted, many_duplicates


@pytest.fixture(autouse=True, scope='module')
def generate_small_arr_for_sorts():
    return [nearly_sorted(100, 3, seed=1),
            rand_int_array(100, -100000, 100000, seed=2),
            rand_int_array(100, -100000, 100000, distinct=True, seed=3),
            reverse_sorted(100),
            many_duplicates(100, seed=4)]


@pytest.fixture(autouse=True, scope='module')
def generate_medium_arr_for_sorts():
    return [nearly_sorted(1000, 3, seed=1),
            rand_int_array(1000, -100000, 100000, seed=2),
            rand_int_array(1000, -100000, 100000, distinct=True, seed=3),
            reverse_sorted(1000),
            many_duplicates(1000, seed=4)]


def test_bubble_sort_light(generate_small_arr_for_sorts):
    for arr in generate_small_arr_for_sorts:
        assert bubble_sort(arr) == sorted(arr)
    arr = rand_float_array(100, seed=12)
    assert bubble_sort(arr) == sorted(arr)


def test_bubble_sort_with_key_light(generate_small_arr_for_sorts):
    for arr in generate_small_arr_for_sorts:
        assert bubble_sort(arr, key=abs) == sorted(arr, key=abs)
    arr = rand_float_array(100, seed=12)
    assert bubble_sort(arr, key=lambda x: -x) == sorted(arr, key=lambda x: -x)


def test_bubble_sort_medium(generate_medium_arr_for_sorts):
    for arr in generate_medium_arr_for_sorts:
        assert bubble_sort(arr) == sorted(arr)
    arr = rand_float_array(100, seed=12)
    assert bubble_sort(arr) == sorted(arr)


def test_bubble_sort_with_key_medium(generate_medium_arr_for_sorts):
    for arr in generate_medium_arr_for_sorts:
        assert bubble_sort(arr, key=lambda x: -3 *
                           x) == sorted(arr, key=lambda x: -3 * x)
    arr = rand_float_array(100, seed=12)
    assert bubble_sort(arr) == sorted(arr)


def test_quick_sort_light(generate_small_arr_for_sorts):
    for arr in generate_small_arr_for_sorts:
        assert quick_sort(arr) == sorted(arr)
    arr = rand_float_array(100)
    assert bubble_sort(arr) == sorted(arr)


def test_quick_sort_with_key_light(generate_small_arr_for_sorts):
    for arr in generate_small_arr_for_sorts:
        assert quick_sort(arr, key=abs) == sorted(arr, key=abs)


def test_quick_sort_medium(generate_medium_arr_for_sorts):
    for arr in generate_medium_arr_for_sorts:
        assert quick_sort(arr) == sorted(arr)
    arr = rand_float_array(10000)
    assert bubble_sort(arr) == sorted(arr)


def test_quick_sort_with_key_medium(generate_medium_arr_for_sorts):
    for arr in generate_medium_arr_for_sorts:
        assert quick_sort(arr, key=lambda x: x *
                          x) == sorted(arr, key=lambda x: x * x)


def test_counting_sort_light(generate_small_arr_for_sorts):
    for arr in generate_small_arr_for_sorts:
        assert counting_sort(arr) == sorted(arr)


def test_counting_sort_medium(generate_medium_arr_for_sorts):
    for arr in generate_medium_arr_for_sorts:
        assert counting_sort(arr) == sorted(arr)


def test_radix_sort_light(generate_small_arr_for_sorts):
    for arr in generate_small_arr_for_sorts:
        assert radix_sort(arr) == sorted(arr)


def test_radix_sort_medium(generate_medium_arr_for_sorts):
    for arr in generate_medium_arr_for_sorts:
        assert radix_sort(arr) == sorted(arr)


def test_bucket_sort_light(generate_small_arr_for_sorts):
    for arr in generate_small_arr_for_sorts:
        assert bucket_sort(arr) == sorted(arr)


def test_bucket_sort_medium(generate_medium_arr_for_sorts):
    for arr in generate_medium_arr_for_sorts:
        assert bucket_sort(arr) == sorted(arr)


def test_heap_sort_light(generate_small_arr_for_sorts):
    for arr in generate_small_arr_for_sorts:
        assert heap_sort(arr) == sorted(arr)


def test_heap_sort_medium(generate_medium_arr_for_sorts):
    for arr in generate_medium_arr_for_sorts:
        assert heap_sort(arr) == sorted(arr)


def test_empty_arr():
    assert heap_sort([]) == quick_sort([]) == radix_sort(
        []) == bubble_sort([]) == bucket_sort([]) == counting_sort([]) == []
