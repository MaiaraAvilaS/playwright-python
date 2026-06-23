import pytest

#@pytest.fixture (scope = "function")
#def preWork(): #scope = módulo
 #   print("I setup browser instance")

    
@pytest.fixture(scope="function")
def preSetupWork():
    print("I setup browser instance")
