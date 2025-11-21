"""Cria um programa que peça ao utilizador para escrever vários números.
O programa deve continuar a pedir números enquanto o número for maior ou igual a zero.
Quando o utilizador escrever um número negativo, o ciclo deve parar.

No fim, o programa deve mostrar a soma de todos os números não negativos introduzidos."""

a = int(input("Introduz o primeiro numero: "))
soma = 0
while a >= 0:
    soma = soma + a
    a = int(input("Introduz mais um numero: "))

print(f"Soma total: {soma}")