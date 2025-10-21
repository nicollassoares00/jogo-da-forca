import random

esportes = ['volei', 'futebol', 'basquete', 'tenis']
esporte_escolhido = random.choice(esportes)
lista_letras_digitadas = []
chances = 3

while True:
    if chances <= 0:
        print(f'Você perdeu!!! A palavra era "{esporte_escolhido}"')
        break
    letra_digitada = input('Digite uma letra: ').lower()
    if len(letra_digitada) != 1:
        print('Digite somente uma letra.')
        continue
    if letra_digitada in lista_letras_digitadas:
        print('Você já digitou essa letra!')
        continue
    lista_letras_digitadas.append(letra_digitada)
    if letra_digitada in esporte_escolhido:
        print('Você acertou a letra!!!')
    else:
        chances -= 1
        print(f'Não existe essa letra na palavra. Restam {chances} chances.')

    esporte_secreto_temporario = ''
    for letra in esporte_escolhido:
        if letra in lista_letras_digitadas:
            esporte_secreto_temporario += letra
        else:
            esporte_secreto_temporario += '_'

    print(f'Palavra atual: {esporte_secreto_temporario}')

    if esporte_secreto_temporario == esporte_escolhido:
        print('Parabéns, você venceu!!! ')
        break
