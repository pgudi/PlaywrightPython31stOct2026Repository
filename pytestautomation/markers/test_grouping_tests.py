import pytest

@pytest.mark.sanity
def test_sanityfirst():
    print("It is a First Sanity testcase")

@pytest.mark.sanity
def test_sanitysecond():
    print("It is a Second Sanity testcase")

@pytest.mark.regression
def test_regressionfirst():
    print("It is a First Regression testcase")

@pytest.mark.regression
def test_regressionsecond():
    print("It is a Second Regression testcase")

@pytest.mark.api
def test_apifirst():
    print("It is a First API testcase")

@pytest.mark.api
def test_apisecond():
    print("It is a Second API testcase")

@pytest.mark.database
def test_databasefirst():
    print("It is a First Database testcase")

@pytest.mark.database
def test_databasesecond():
    print("It is a Second Database testcase")

