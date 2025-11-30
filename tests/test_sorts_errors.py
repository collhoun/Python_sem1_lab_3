import pytest
from src.sorts import counting_sort


def test_count_sort_type_err():
    with pytest.raises(TypeError) as e:
        counting_sort([1, 2, 3, 3.4])  # type: ignore
    assert "Неверный тип данных" == e.value.args[0]


def test_radix_sort_type_err():
    with pytest.raises(TypeError) as e:
        counting_sort([1, 2, 3, 3.4])  # type: ignore
    assert "Неверный тип данных" == e.value.args[0]
