def titulo(txt):
    print('\\033[31m='*40)
    print(txt.center(40))
    print('='*40)


def escolha_frases_casamento(nome):
    import random
    frases_casamento = [f'{nome} Quando o meu caminho cruzou com o seu, senti algo completamente novo. Eu te amo e quero muito continuar essa história ao seu lado. Casa comigo?',f'{nome} Você é lar, é proteção, é música, é poesia, é vendaval... é minha futura esposa?',f'{nome} A vida sem você não tem nenhum sentido porque você me completa com tudo o que é bom. Aceita se casar comigo?',f'{nome} Não sei se você se recorda, mas eu tinha tanto receio no início. Não quis me abrir rápido, tive dúvidas se o nosso sentimento era recíproco e acabei por me aproximar sempre com cautela. Mas você desafiou tudo isso e permitiu que o meu coração encontrasse a segurança que sempre pediu. Eu te amo tanto! Hoje me sinto preparado para te chamar para um próximo passo: quer casar comigo?']

    return random.choice(frases_casamento)



def escolha(esc):
    if esc == 1:
        print('\nFico muito feliz que você tenha falado SIM! Você não vai se arrepender!')
    elif esc == 2:
        print('\nFico muito triste que você tenha falado NÃO! Mas vida que segue, nem te queria mesmo! kkkkkkkkk')


def op(opcao):
    if opcao == 1:
        from service import pedido_casamento
        pedido_casamento()
    else:
        print('Ainda não fizemos a função para essa opção!')
