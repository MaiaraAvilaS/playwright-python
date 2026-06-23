#Classes são protótipos definidos pelo usuário
#A palavra-chave 'self' é obrigatória para acessar variáveis dentro dos métodos
#Variáveis de instância e variáveis de classe têm propósitos diferentes
#O nome do construtor deve ser __init__
#A palavra-chave 'new' não é necessária quando você cria um objeto


class Calculadora:
    num = 100 #classe da variável
    #construtor padrão
    
   # def __init__(self, a, b):
    #    print("Eu estou chamando automaticamente quando o objeto é criado")
        #self.primeiroNumero = a
        #self.segundoNumero = b

    def __init__ (self): #construtor
         print("Eu estou chamando automaticamente quando o objeto é criado")
    
    def getDados(self, a, b): #método/função
       self.primeiroNumero = a
       self.segundoNumero = b
 
    def Soma(self):
        return self.primeiroNumero + self.segundoNumero + Calculadora.num   


obj = Calculadora() #criando objeto do tipo calculadora
obj.getDados(2, 3) #chamando o método da classe calculadora atribuindo dois valores
print(obj.Soma()) #impressão do resultado do método soma

obj1 = Calculadora()
obj1.getDados(4, 5)
print(obj1.Soma())

