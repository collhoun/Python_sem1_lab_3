from functools import lru_cache
from src.exceptions import NonExistentMemberOfSequence, NonExistentFactorial


def factorial(n: int) -> int:
    """итеративное вычисление факториала

    Args:
        n (int): число, факториал которого нужно вычислить

    Raises:
        NonExistentMemberOfSequence: попытка определить несуществующий факториал
        TypeError: ошибка если неверный тип данных n
    Returns:
        int: результат вычисления
    """
    if n == 1 or n == 0:
        return 1
    if not isinstance(n, int):
        raise TypeError("Ошибка: неверный тип данных")
    if n < 0:
        raise NonExistentFactorial(
            "Ошибка: попытка определить несуществующий факториал")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


@lru_cache
def factorial_recursive(n: int) -> int:
    """рекурсивное вычисление факториала

    Args:
        n (int): число, факториал которого нужно вычислить

    Raises:
        NonExistentMemberOfSequence: попытка определить несуществующий факториал
        TypeError: ошибка если неверный тип данных n
    Returns:
        int: результат вычисления
    """
    if n == 1 or n == 0:
        return 1
    if not isinstance(n, int):
        raise TypeError("Ошибка: неверный тип данных")
    if n < 0:
        raise NonExistentFactorial(
            "Ошибка: попытка определить несуществующий факториал")
        pass
    return n * factorial_recursive(n - 1)


def fibo(n: int) -> int:
    """вычисление n-ого члена последовательности фибоначчи

    Args:
        n (int): номер члена последовательности

    Raises:
        NonExistentMemberOfSequence: попытка определить несуществующий член последовательности
        TypeError: ошибка если неверный тип данных n
    Returns:
        int: число, являющееся n-ым членом полследовательности
    """
    if n == 0 or n == 1:
        return n
    if not isinstance(n, int):
        raise TypeError("Ошибка: неверный тип данных")
    if n < 0:
        raise NonExistentMemberOfSequence(
            "Ошибка: попытка определить несуществующий член последовательности")
    f1, f2 = 0, 1
    for _ in range(1, n):
        f1, f2 = f2, f1 + f2
    return f2


@lru_cache
def fibo_recursive(n: int) -> int:
    """рекрсивное вычисление n-ого члена последовательности фибоначчи

    Args:
        n (int): номер члена последовательности

    Raises:
        NonExistentMemberOfSequence: попытка определить несуществующий член последовательности
        TypeError: ошибка если неверный тип данных n
    Returns:
        int: число, являющееся n-ым членом полследовательности
    """
    if n == 0 or n == 1:
        return n
    if not isinstance(n, int):
        raise TypeError("Ошибка: неверный тип данных")
    if n < 0:
        raise NonExistentMemberOfSequence(
            "Ошибка: попытка определить несуществующий член последовательности")
    return fibo_recursive(n - 1) + fibo_recursive(n - 2)
