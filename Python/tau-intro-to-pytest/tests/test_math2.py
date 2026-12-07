# Multiplication test ideas:

# EQUIVALENCE CLASSES
# two positive integers
# multiply by 1 (identity)
# multiply by 0 (zero)
# positive by negative
# negative by negative
# floats

# We should be able to create a test suite for this class of test

import pytest

products = [
    (2, 3, 6),
    (1, 99, 99),
    (0, 99 , 0),
    (3, -4, -12),
    (-5, -5, 25),
    (2.5, 6.7, 16.75)
]

@pytest.mark.parametrize('a, b, product', products)
def test_multiplication(a, b, product):
    assert a * b == product
