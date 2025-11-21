"""Cria um programa que faz duas perguntas ao utilizador:

Pedir um número ao utilizador até que ele escreva um número diferente de zero.

Depois, pedir um segundo número, novamente até que seja igual de zero.

Cada pergunta deve usar o seu próprio ciclo while."""

a= int(input("Primeiro numero: "))
b= int(input("Segundo numero: "))

while a == 0:
    a= int(input("Primeiro numero: "))

while b != 0:
    b = int(input("Segundo numero:"))
