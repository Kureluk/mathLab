import math

#1

a = int(input("a: "))
b = int(input("b: "))
n = int(input("n: "))

if n >= 0:
    terms = []
    for k in range(n + 1):
        coef = math.comb(n, k) 
        terms.append(f"({coef} * ({a}x)^{n - k} * ({b}y)^{k})")

    print(" + ".join(terms))

#2

a = int(input("Введіть a: "))
b = int(input("Введіть b: "))
n = int(input("Введіть n: "))
j = int(input("Введіть j: "))

if 0 <= j <= n:
    coef = math.comb(n, j) * (a ** j) * (b ** (n - j))
    print(f"Коефіцієнт {coef}")


#3

# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# n = int(input("n: "))

# if n >= 0:
#     terms = []
#     for k1 in range(n, -1, -1):
#         for k2 in range(n - k1, -1, -1):
#             k3 = n - k1 - k2

#             poly_coef = math.factorial(n) // (math.factorial(k1) * math.factorial(k2) * math.factorial(k3))

#             coef = poly_coef * (a ** k1) * (b ** k2) * (c ** k3)

#             terms.append(f"({poly_coef} ({a}x)^{k1} ({b}y)^{k2} ({c}z)^{k3})")

#     print(" + ".join(terms))


# #4

# a = int(input("a: "))
# b = int(input("b: "))
# c = int(input("c: "))
# n = int(input("n: "))
# i = int(input("i: "))
# j = int(input("j: "))
# k = int(input("k: "))

# if n >= 0 and i >= 0 and j >= 0 and k >= 0 and (i + j + k == n):

#     poly_coef = math.factorial(n) // (math.factorial(i) * math.factorial(j) * math.factorial(k))

#     coef = poly_coef * (a ** i) * (b ** j) * (c ** k)
    
#     print(f"Коефіцієнт біля x^{i} y^{j} z^{k} дорівнює: {coef}")