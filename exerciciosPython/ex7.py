#Crie uma classe chamada BasicCalculator. Defina um construtor que inicialize dois números. Use os números 10 e 5.
#Implemente métodos para: Adição, Subtração,  Multiplicação, Divisão
#Cada método deve retornar o resultado da operação.
#Crie uma instância da classe BasicCalculator e demonstre o funcionamento de cada método.

class BasicCalculator:
    primeiroNum = 10
    segundoNum = 5

    def __init__(self, a, b):
        self.primeiroNumero = a
        self.segundoNumero = b

    def addition(self):
        return self.primeiroNumero + self.segundoNumero 

    def subtraction(self):   
        return self.primeiroNumero - self.segundoNumero 
    
    def multiplication(self):   
        return self.primeiroNumero * self.segundoNumero

    def division(self):   
        return self.primeiroNumero / self.segundoNumero 
    
obj = BasicCalculator(10,5)


print(f"Addition: {obj.primeiroNumero} + {obj.segundoNumero} = {obj.addition()}")
print(f"Subtraction: {obj.primeiroNumero} - {obj.segundoNumero} = {obj.subtraction()}")
print(f"Multiplication: {obj.primeiroNumero} * {obj.segundoNumero} = {obj.multiplication()}")
print(f"Division: {obj.primeiroNumero} / {obj.segundoNumero} = {obj.division()}")

