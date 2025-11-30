from src.fib_and_fact import factorial, factorial_recursive, fibo, fibo_recursive
from src.exceptions import NonExistentMemberOfSequence, NonExistentFactorial
import pytest


def test_factorial_0():
    assert factorial(0) == 1


def test_factorial_1():
    assert factorial(1) == 1


def test_factorial_2():
    assert factorial(5) == 120


def test_factorial_3():
    assert factorial(15) == 1307674368000


def test_factorial_4():
    assert factorial(2 + 3 * 2) == 40320


def test_factorial_err():
    with pytest.raises(NonExistentFactorial) as e:
        factorial(-1)
    assert "Ошибка: попытка определить несуществующий факториал" == e.value.args[0]


def test_factorial_rec_0():
    assert factorial_recursive(0) == 1


def test_factorial_res_1():
    assert factorial_recursive(1) == 1


def test_factorial_rec_2():
    assert factorial_recursive(5) == 120


def test_factorial_rec_3():
    assert factorial_recursive(15) == 1307674368000


def test_factorial_rec_4():
    assert factorial_recursive(2 + 3 * 2) == 40320


def test_factorial_rec_err():
    with pytest.raises(NonExistentFactorial) as e:
        factorial_recursive(-1241242)
    assert "Ошибка: попытка определить несуществующий факториал" == e.value.args[0]


def test_fibo_0():
    assert fibo(0) == 0


def test_fibo_1():
    assert fibo(1) == 1


def test_fibo_2():
    assert fibo(5) == 5


def test_fibo_3():
    assert fibo(15) == 610


def test_fibo_4():
    assert fibo(2 + 3 * 2) == 21


def test_fibo_err():
    with pytest.raises(NonExistentMemberOfSequence) as e:
        fibo(-1241242)
    assert "Ошибка: попытка определить несуществующий член последовательности" == e.value.args[
        0]


def test_fibo_rec_0():
    assert fibo_recursive(0) == 0


def test_fibo_rec_1():
    assert fibo_recursive(1) == 1


def test_fibo_rec_2():
    assert fibo_recursive(5) == 5


def test_fibo_rec_3():
    assert fibo_recursive(15) == 610


def test_fibo_rec_4():
    assert fibo_recursive(2 + 3 * 2) == 21


def test_fibo_rec_err():
    with pytest.raises(NonExistentMemberOfSequence) as e:
        fibo_recursive(-1241242)
    assert "Ошибка: попытка определить несуществующий член последовательности" == e.value.args[
        0]
