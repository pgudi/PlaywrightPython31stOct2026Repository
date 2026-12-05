from sourcecode.arithmetic import multiply
from sourcecode.arithmetic import multiply1

def test_multiply_two_positive_numbers():
    expected=45
    actual=multiply(9, 5)
    assert (expected==actual)

def test_multiply_two_negative_numbers():
    expected=110
    actual=multiply(-11, -10)
    assert (expected==actual)

def test_multiply_positive_and_negative():
    expected=-81
    actual=multiply(-9, 9)
    assert (expected==actual)

def test_multiply_positive_number_zero():
    expected=0
    actual=multiply(45, 0)
    assert (expected==actual)

def test_multiply_negative_number_zero():
    expected=0
    actual=multiply(-17, 0)
    assert (expected==actual)

def test_multiply_many_numbers():
    expected=120
    actual=multiply1([1,2,3,4,5])
    assert (expected==actual)