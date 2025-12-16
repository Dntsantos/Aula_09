######## ATIVIDADE 2 #########

def calcula_multa(excedente):
    multa = excedente * MULTA_KG
    return multa

MULTA_KG = 4.00
QUILOS_PERMITIDOS = 100

peso_pescado = float(input('informe o peso: '))

if peso_pescado > QUILOS_PERMITIDOS:
    excedente = peso_pescado - QUILOS_PERMITIDOS
    vl_multa = calcula_multa(excedente)
    print(f'O valor da multa é {vl_multa}')
else:
    print('Não há multa a pagar!')

print('Programa encerrado')

######## ATIVIDADE 3 #########

def class_peso(peso, altura):
    imc = peso / altura
    if imc < 16.9:
        print('Muito abaixo')
    elif imc 

peso = float(input('Informe o peso: '))
altura = float(input('Informe a altura: '))





