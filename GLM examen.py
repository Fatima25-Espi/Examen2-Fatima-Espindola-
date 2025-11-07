# Método Congruencial Multiplicativo
# Fórmula: Xn+1 = (a * Xn) mod m

# Parámetros del generador
a = 5        # Constante multiplicativa
m = 16       # Módulo
semilla = 3  # Valor inicial (X0)
n = 10       # Cantidad de números a generar

# Lista para guardar los números generados
numeros = []

# Generación de números
x = semilla
for i in range(n):
    x = (a * x) % m  # Fórmula del método
    numeros.append(x)

# Mostrar resultados
print("Números pseudoaleatorios generados:")
print(numeros)

# Si quieres los valores entre 0 y 1 (normalizados)
numeros_normalizados = [num / m for num in numeros]
print("\nNúmeros aleatorios normalizados (0 a 1):")
print(numeros_normalizados)
