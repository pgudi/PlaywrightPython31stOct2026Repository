import pytest

@pytest.mark.parametrize(
    "num1, num2, result",[(10,20,30), (5,35,40), (60,30,90)]
)
def test_numaric_params1(num1, num2, result):
    assert ((num1 + num2) == result)

@pytest.mark.parametrize(
    "customername,email,location",
    [("Dell Service","services@dell.com","Boston"),("HP Support","support@hp.com","New York"),("Lenovo","info@lenovo.com","Dallas")]
)
def test_string_params1(customername, email, location):
    print("Customer Name :",customername)
    print("Customer Email :",email)
    print("Customer Location :",location)
    print("----------------------")