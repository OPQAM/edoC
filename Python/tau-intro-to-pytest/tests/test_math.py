import pytest

def test_one_plus_one():
    assert 1 + 1 == 1       # Complete pytest case


def test_one_plus_two():
    a = 1
    b = 2
    c = 3
    assert a + b == c

# Using pytest.raises to handle Expected Exceptions
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError) as e:
        num = 1 / 0

    assert 'division by zero' in str(e.value)