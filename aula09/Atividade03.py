####### ATIVIDADE 3 #######

def class_peso(peso, altura):
    imc = peso / (altura * altura)
    return imc


peso = float(input('Informe o peso: '))
altura = float(input('Informe a altura: '))
imc = class_peso(peso,altura)

if imc < 16.9:
    print(f'{imc} \nMuito abaixo')
elif imc <= 18.4:
    print(f'{imc} \nAbaixo do peso')
elif imc <= 24.9:
    print(f'{imc} \nPeso normal')
elif imc <= 29.9:
    print(f'{imc} \nAcima do peso')
elif imc <= 34.9:
    print(f'{imc} \nObesidade grau 1')
elif imc <= 40:
    print(f'{imc} \nObesidae grau 2')
elif imc > 40:
    print(f'{imc} \nObesidade grau 3')


# peso = float(input('Informe o peso: '))
# altura = float(input('Informe a altura: '))