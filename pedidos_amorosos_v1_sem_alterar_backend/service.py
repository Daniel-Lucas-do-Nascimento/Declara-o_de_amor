from utills import escolha_frases_casamento,escolha

def pedido_casamento():
    nome = input('Digite o nome da pessoa que você deseja enviar esse pedido de CASAMENTO: ')
    frase = escolha_frases_casamento(nome)
    print(f'\\n{frase}\\n')
    print('''[1] - SIM
[2] - NÃO\\n''')
    while True:
        try:
            esc = int(input('Digite a opção desejada: '))
            if esc in [1,2]:
                escolha(esc)
                break
            else:
                print('Opção inválida! Digite novamente!')
        except ValueError:
            print('Digite um número inteiro!')
