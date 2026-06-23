#instalações, código reutilizáveis
import pytest


@pytest.fixture(scope = "module") #fixture é usado quando é necessário rodar um código antes do teste em si
def preWork(): #scope = módulo
    print("I setup browser instance")
    return "fail"

@pytest.fixture(scope = "function")
def secondWork(): #scope = módulo
    print("I setup secondWork instance")
    yield #pausa: o teste irá executar a próxima linha de código e depois retornar
    print("tear down validation")
    

def test_inicialCheck(preWork):
    print("This is first test")
    assert preWork == "fail"

def test_SecondCheck(preSetupWork):
    print("This is second test")    