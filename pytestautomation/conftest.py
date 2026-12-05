import pytest

@pytest.fixture(scope="function")
def setup():
    print("Launch chromium browser and Navigate URL and Login ito the Application!!!")
    yield
    print("Logout from the Application Successfully and Close the chromium Browser")


@pytest.fixture(scope="class")
def setup_class():
    print("Launch chromium browser and Navigate URL and Login ito the Application!!!")
    yield
    print("Logout from the Application Successfully and Close the chromium Browser")

@pytest.fixture(scope="module")
def setup_module():
    print("Launch chromium browser and Navigate URL and Login ito the Application!!!")
    yield
    print("Logout from the Application Successfully and Close the chromium Browser")