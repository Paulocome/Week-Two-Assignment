# Crie uma lista vazia chamada my_list
my_list = []

# Adicione os elementos 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# Insira o valor 15 na segunda posição (índice 1)
my_list.insert(1, 15)

# Estenda my_list com a lista [50, 60, 70]
my_list.extend([50, 60, 70])

# Remova o último elemento
my_list.pop()

# Ordene a lista em ordem ascendente
my_list.sort()

# Encontre e imprima o índice do valor 30
index_30 = my_list.index(30)
print("Índice do valor 30:", index_30)

# Para ver o estado final da lista
print("Lista final:", my_list)
