
import pytest

from calculator import add, divide, average


def test_add():
    assert add(10, 20) == 30


def test_divide():
    assert divide(20, 5) == 4


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
        
def test_average():
    assert average([10, 20, 30]) == 20
