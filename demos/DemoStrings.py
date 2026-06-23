str = "Maiara.Avila"
str1 = "Avila"
str2 = "Mai"
str3 = " great "

print(str[1])        #a
print(str[0:6])      #se você quiser pegar parte de um texto em Python 
print(str + str1)    #concatenação
print(str2 in str)   #verificar se um texto contém outro 

var = str.split(".")
print(var)
print(var[0])

print(str3.strip())
print(str3.lstrip())
print(str3.rstrip())

