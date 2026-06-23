#Crie um dicionário chamado car com as seguintes chaves: make, model, year e color. 
#Atribua valores apropriados para cada chave:
#"make": "Toyota"
#"model": "Camry"
#"year": 2020
#"color": "Blue"
#Imprima o valor associado à chave model. Adicione uma nova chave chamada owner e atribua a ela o nome "Rahul".
#Imprima o dicionário completo.

car = {"make": "Toyota", "model": "Camry", "year":2020, "color":"Blue"}

print("Car model: " + str(car["model"]))

car["owner"] = "Rahul"

print("Updated car dictionary: " + (str(car)))

