import pytest

@pytest.mark.skip
def test_firsttest():
    print("It is a First Unit Test case")

def test_secondtest():
    print("It is a Second Unit Test case")

def test_thirdtest():
    print("It is a Third Unit Test case")

def test_fourthttest():
    print("It is a Fourth Unit Test case")

def test_fifthtest():
    print("It is a Fifth Unit Test case")

@pytest.mark.skip
def test_sixthtest():
    print("It is a Sixth Unit Test case")

def test_seventhtest():
    print("It is a Seventh Unit Test case")

def test_eightthtest():
    print("It is a Eighth Unit Test case")

@pytest.mark.xfail
def test_ninethtest():
    print("It is a Nineth Unit Test case")