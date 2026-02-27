# Programa Calculadora Python
# Disciplina Fundamentos de Programação
# Data: 26/02/2026


print("#################################################################")
print("                        Calculadora Python                       ")
print("#################################################################")

import math
import sys

print("Tecle a opção desejada e aperte ENTER: ")
print("1 -SOMA")
print("2 -SUBTRAÇAO")
print("3 -MULTIPLICAÇÃO")
print("4 -DIVISÃO")
print("5 -POTENCIAÇÃO")
print("6 -RAIZ")


op = input("Opção Desejada: ")
op = int(op)

if (op>6 or op<1):
	print ("ERRO FATAL!")
	input()
	exit()

if (op == 6):
	a = input("Entre com o valor de A: ")
	a = int(a)
else:
	a = input("Entre com o valor de A: ")
	a = int(a)
	b = input("Entre com o valor de B: ")
	b = int(b)

if ( op == 1 ):
	print("A soma é: ", a+b)

elif ( op == 2 ):
	print("A subtração é: ", a-b)

elif ( op == 3 ):
	print("A subtração é: ", a*b)

elif ( op == 4 ):
	print("A subtração é: ", a/b)

elif ( op == 5 ):
	print("A subtração é: ", a**b)

elif ( op == 6 ):
	print("A Raiz é: ", math.sqrt (a))

input ()


