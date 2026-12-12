from utills import escolha_frases_casamento,escolha_frases_namoro,escolha,frases_encontro

def pedido_casamento(nome):
    frase = escolha_frases_casamento(nome)
    print()
    print(f'\033[33m"',frase,'"\033[m')
    print()
    print('''\033[31m[1] - SIM
[2] - NÃO\n''')
    while True:
        try:
            esc = int(input('Digite a opção desejada: '))
            if esc in [1,2]:
                escolha(esc)
                break
            else:
                print('Opção inválida! Digite ([1] Sim ou [2] Não)!')
        except ValueError:
            print('Digite um número inteiro!')



def pedido_namoro(nome):
    frase = escolha_frases_namoro(nome)
    print()
    print('\033[33m"',frase,'"\033[m')
    print()
    print('''\033[31m[1] Sim
[2] Não''')
    print()
    while True:
        try:
            esc = int(input('Digite a sua escolha: '))
            if esc in [1,2]:
                escolha(esc)
                break
            else:
                print('Opção inválida! Digite ([1] Sim ou [2] Não)!')
        except ValueError:
            print('Erro!! Digite um número inteiro!')



def pedido_encontro(nome):
    frase = frases_encontro(nome)
    print()
    print('\033[33m"',frase,'"\033[m')
    print()
    print('''\033[31m[1] Sim
[2] Não''')
    print()
    while True:
        try:
            esc = int(input('Digite a sua escolha: '))
            if esc in [1,2]:
                escolha(esc)
                break
            else:
                print('Opção inválida! Digite ([1] Sim ou [2] Não)!')
        except ValueError:
            print('Erro!! Digite um número inteiro!')
    
