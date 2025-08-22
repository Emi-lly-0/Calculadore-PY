numero1= float(input("Digite:"))
numero2= float(input("Digite:"))

operacao= input ("Escolha a operação(+, -, *, /):")
if operacao== "+":
    resultado= numero1 + numero2
elif operacao=="-":
    resultado=numero1-numero2
elif operacao=="*":
    resultado=numero1*numero2
elif operacao=="/":
    resultado=numero1/numero2
else:
    print("Operação inválida")

print("Resultado:", resultado)
