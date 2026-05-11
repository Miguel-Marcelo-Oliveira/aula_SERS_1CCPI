# Comparação entre loop simples e NumPy
import numpy as np
import time

inicio = time.time()
soma = 0
for i in range(10**6):
    soma += 1
fim = time.time()
print(fim - inicio, "segundos")
print(soma)

print()
inicio = time.time()
soma_np = np.sum(np.arange(10**6))
fim = time.time()
print(fim - inicio, "segundos")
print(soma)

# Utilizando equação matemática
print()
n = 10**6
inicio = time.time()
soma = n * (n-1) / 2
fim = time.time()
print(fim - inicio, "segundos")
print(soma)
