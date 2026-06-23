
from demos.DemoOops import Calculadora

class Heranca(Calculadora):
    num2 = 200

    def __init__(self, a, b):
        super().__init__()
        #super().getDados(a, b)    
        self.getDados(a,b)
        
    def getCompletarDados(self):
        return self.num2 + self.num + self.Soma()


obj = Heranca(2, 10)
print(obj.getCompletarDados())
