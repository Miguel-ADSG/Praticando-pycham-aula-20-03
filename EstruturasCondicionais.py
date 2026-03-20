idade = int(input("idade: "))

if idade >= 18:
    print("Maior de Idade")
else:
    print("Menor de idade")

erros = int((input("erros: ")))

if erros == 0:
     print("Estável")
elif erros <= 5:
     print("Ajustes")
else:
    print("Crítico")