####### ATIVIDADE 3 #######

def class_peso(peso, altura):
    imc = peso / (altura * altura)
    return imc


peso = float(input('Informe o peso: '))
altura = float(input('Informe a altura: '))
imc = class_peso(peso,altura)

if imc <= 16.9:
    print('Muito abaixo')
elif imc < 18.4:
    print('Abaixo do peso')
elif imc < 24.9:
    print('Peso normal')
elif imc < 29.9:
    print('Acima do peso')
elif imc < 34.9:
    print('Obesidade grau 1')
elif imc < 40:
    print('Obesidae grau 2')
elif imc > 40:
    print('Obesidade grau 3')


# peso = float(input('Informe o peso: '))
# altura = float(input('Informe a altura: '))