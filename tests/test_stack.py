import pytest
from src.stack_struct import Stack
from src.exceptions import EmptyStackError


def test_init_empty():
    stack = Stack()
    assert stack.is_empty() is True
    assert len(stack) == 0


def test_push_one_el():
    stack = Stack()
    stack.push(5)
    assert stack.is_empty() == False
    assert len(stack) == 1
    assert stack.peek() == 5
    assert stack.min() == 5


def test_push_some_elements():
    stack = Stack()
    stack.push(3)
    stack.push(1)
    stack.push(4)
    stack.push(1)

    assert len(stack) == 4
    assert stack.peek() == 1
    assert stack.min() == 1


def test_pop_single_el():
    stack = Stack()
    stack.push(10)
    popped = stack.pop()

    assert popped == 10
    assert stack.is_empty() == True
    assert len(stack) == 0


def test_pop_some_el():
    stack = Stack()
    stack.push(5)
    stack.push(2)
    stack.push(8)
    stack.push(2)

    assert stack.min() == 2

    assert stack.pop() == 2
    assert stack.min() == 2

    assert stack.pop() == 8
    assert stack.min() == 2

    assert stack.pop() == 2
    assert stack.min() == 5

    assert stack.pop() == 5
    assert stack.is_empty() == True


def test_peek_empty_stack():
    stack = Stack()
    with pytest.raises(EmptyStackError) as e:
        stack.peek()
    assert 'Ошибка: пустой стек' == e.value.args[0]


def test_pop_empty_stack():
    stack = Stack()
    with pytest.raises(EmptyStackError) as e:
        stack.pop()
    assert 'Ошибка: пустой стек' == e.value.args[0]


def test_min_empty_stack():
    stack = Stack()
    with pytest.raises(EmptyStackError) as e:
        stack.min()
    assert 'Ошибка: пустой стек' == e.value.args[0]


def test_min_after_push_pop():
    stack = Stack()
    stack.push(7)
    stack.push(3)
    stack.push(9)
    stack.push(1)
    stack.push(4)

    assert stack.min() == 1

    stack.pop()
    assert stack.min() == 1

    stack.pop()
    assert stack.min() == 3

    stack.pop()
    assert stack.min() == 3

    stack.pop()
    assert stack.min() == 7


def test_duplicate_minima():
    stack = Stack()
    stack.push(2)
    stack.push(1)
    stack.push(1)
    stack.push(3)

    assert stack.min() == 1

    stack.pop()
    assert stack.min() == 1

    stack.pop()
    assert stack.min() == 1

    stack.pop()
    assert stack.min() == 2


def test_len_magic_method():
    stack = Stack()
    assert len(stack) == 0

    stack.push(1)
    assert len(stack) == 1

    stack.push(2)
    assert len(stack) == 2

    stack.pop()
    assert len(stack) == 1


def test_push_negative_numbers():
    stack = Stack()
    stack.push(-5)
    stack.push(-1)
    stack.push(-10)

    assert stack.min() == -10
    assert stack.peek() == -10

    stack.pop()
    assert stack.min() == -5


def test_push_zero():
    stack = Stack()
    stack.push(0)
    stack.push(-1)
    stack.push(1)

    assert stack.min() == -1
    assert stack.peek() == 1
