# Peça ao usuário para digitar 3 notas e armazene em uma lista. Depois, calcule a média dessas notas.
n1 = float(input("digite a primeira nota "))
n2 = float(input("digite a segunda nota "))
n3 = float(input("digite a terceira nota "))
notas = [n1, n2, n3]
med = (n1 + n2 + n3)/3

print("sua média é: ", med)