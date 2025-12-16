####### atividade #######

def calcula_multa(p):
    (p - 100) * 4
    return p

peso = float(input('Qual o peso da mercadoria? '))
if peso > 100:
    calcula_multa(p)

elif peso < 100:
    print(f'O peso é {peso}')

