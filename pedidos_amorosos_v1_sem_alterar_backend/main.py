from utills import titulo,op
titulo('Sistema de Pedidos amorosos')
print('''[1] - Pedido de casamento
[2] - Pedido de namoro
[3] - Encontro
[3] - Sair''')

try:
    op(int(input('Digite o tipo do seu pedido: ')))
except ValueError:
    print('Digite um valor inteiro!')
