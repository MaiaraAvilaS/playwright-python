values = [1, 2, "mai", 4, 5]

#print(values[-1], values[1])
#print(values[0:5])

#values.insert(3, "Maia") #primeiro a posição e depois o dado a ser inserido (string)

values.insert(5, 2) #primeiro a posição e depois o dado a ser inserido (inteiro)
del values[1]
print(values)