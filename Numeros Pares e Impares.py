"""Cria um programa que peça dois números ao utilizador (início e fim).
Depois, o programa pede ao utilizador para escolher uma opção:

1 – Mostrar números pares
2 – Mostrar números ímpares


Com base na escolha, o programa deve usar um ciclo for para mostrar:

todos os pares, se o utilizador escolher 1

todos os ímpares, se escolher 2

Se o utilizador escolher outra opção, o programa deve escrever “Opção inválida”.

No fim, o programa deve mostrar a palavra “FIM”."""

a= int(input('Entre com o primeiro numero: '))
b= int(input('Entre com o segundo numero: '))
escolha = int(input('1 - Par \n2 - Impar \nEscolha a opção: '))
print()

if escolha == 1:
    print('Os números pares são:')
    print()
elif escolha == 2:
    print('Os números impares são:')
    print()

for x in range (a,b+1):
    if escolha == 1:
        if x % 2 == 0:
            print(x, end=' ')
    elif escolha == 2:
        if x % 2 == 1:
            print(x, end=' ')
    else:
        print('Opção inválida')
        break

print()
print('FIM')