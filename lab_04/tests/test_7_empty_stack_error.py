import pytest

from algorithmpack import stack


def test_empty_stack_pop():
    s = stack.Stack()

    with pytest.raises(IndexError):
        s.pop()
        
def test_empty_stack_peek():
    s = stack.Stack()

    with pytest.raises(IndexError):
        s.peek()