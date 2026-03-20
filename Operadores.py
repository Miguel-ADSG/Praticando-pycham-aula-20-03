 #Praticando1
#try:
#    num1 = int(input("Digite o primeiro número intero: "))
#    num2 = int(input("Digite outro número inteiro"))
#except:
#    print("Formato de número incorreto")

#print("num1 == num2",num1 == num2)
#print("num1 != num2",num1 != num2)
#print("num1 > num2",num1 > num2)
#print("num1 < num2",num1 < num2)
#print("num1 >= num2",num1 >= num2)
#print("num1 <= num2",num1 <= num2)

 #Praticando2
#try:
#    tentativas = int(input("Digite o número de tentativas realizadas: "))
#except:
#    print("Ocorreu um erro")

#if tentativas < 0:
#    print("Entrada inválida")
#elif tentativas <= 3:
#    print("Acesso permitido")
#elif tentativas <= 5:
#    print("Atenção")
#else:
#    print("Conta bloqueada")

try:
    percentual = float(input("Digite o número percentual de uso do disco: "))
except:
    print("Ocorreu um erro")

if percentual <= 70:
    print("Seguro")
elif 70 < percentual <= 85:
    print("Atenção")
elif 85 < percentual <= 95:
    print("Alerta")
else:
    print("Cítico")