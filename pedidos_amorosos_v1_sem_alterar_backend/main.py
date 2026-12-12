from utills import titulo,op
import time
while True:
    titulo('Sistema de Pedidos amorosos Para Pessoas Super Tímidas')
    print('''[1] - Pedido de casamento
[2] - Pedido de namoro
[3] - Encontro
[4] - Sair''')

    try:
        tipo = int(input('Digite o tipo do seu pedido: '))
        if tipo == 4:
            print('Saindo do Sistema de Pedidos amorosos...')
            time.sleep(1)
            break
        else:
            op(tipo)
    except ValueError:
        print('Digite um valor inteiro!')
