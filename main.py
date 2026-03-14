print("Bem vindo ao programa de análise de IMC!")

nome = input("Qual é o seu nome? ")

print(f"Seja muito bem vindo,{nome}")

peso = int(input("Qual é o seu peso (Kg)? "))
altura = int(input("Qual é a sua altura (m)? "))   

imc = peso / altura ** 2 

print(f'Seu imc é {imc}')

if(imc < 18):
    print("Você está abaixo do peso ideal!")

elif(18 <= imc <25):
    print("Você está no peso ideal!")

elif(25<=imc<30):
    print("Você está com sobrepeso!")

elif(30<=imc<35):
    print("Você está com obesidade do grau I!")

elif(35<=imc<40):
    print("Você está com obesidade do grau II!")

else:
    print("Você está com obesidade do grau III!")

