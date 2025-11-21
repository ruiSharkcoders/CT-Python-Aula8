"""Cria um programa que peça dois números ao utilizador (início e fim) e depois apresente o seguinte menu:

1 – Somar números pares
2 – Somar números ímpares


Com base na escolha do utilizador, o programa deve:

Mostrar todos os números pares ou ímpares no intervalo indicado

Calcular a soma desses números

Mostrar o resultado final"""



a= int(input('Entre com o primeiro numero: '))
b= int(input('Entre com o segundo numero: '))
escolha = int(input('1 - Par \n2 - Impar \nEscolha a opção: '))
soma = 0
print()

#primeiro código
if escolha == 1:
    print('Os números pares são:')
    print()
elif escolha == 2:
    print('Os números impares são:')
    print()

#segundo código
for x in range (a,b+1):
    if escolha == 1:
        if x % 2 == 0:
            soma += x
            print(x, end=' ')
    elif escolha == 2:
        if x % 2 == 1:
            soma += x
            print(x, end=' ')
    else:
        print('Opção inválida')
        break

#terceiro código
print()
if escolha == 1:
    print()
    print('A soma dos numeros pares é',soma)
elif escolha == 2:
    print()
    print('A soma dos numeros impares é',soma)