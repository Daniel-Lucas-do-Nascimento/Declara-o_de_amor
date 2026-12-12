import random


def titulo(txt):
    print('\033[31m='*40)
    print(txt.center(40))
    print('='*40)


def escolha_frases_casamento(nome):
   frases_casamento = [f'{nome} Quando o meu caminho cruzou com o seu, senti algo completamente novo. Eu te amo e quero muito continuar essa história ao seu lado. Casa comigo?',f'{nome} Você é lar, é proteção, é música, é poesia, é vendaval... é minha futura esposa?',f'{nome} A vida sem você não tem nenhum sentido porque você me completa com tudo o que é bom. Aceita se casar comigo?',f'{nome} Não sei se você se recorda, mas eu tinha tanto receio no início. Não quis me abrir rápido, tive dúvidas se o nosso sentimento era recíproco e acabei por me aproximar sempre com cautela. Mas você desafiou tudo isso e permitiu que o meu coração encontrasse a segurança que sempre pediu. Eu te amo tanto! Hoje me sinto preparado para te chamar para um próximo passo: quer casar comigo?']

   return random.choice(frases_casamento)



def escolha_frases_namoro(nome):
    frases = [f'{nome} Algumas pessoas entram nas nossas vidas de surpresa. Você entrou na minha num momento em que eu não estava esperando nada. Mas, depois de ter entrado, me fez pensar em como aguentei viver tanto tempo sem você. Aceita namorar comigo?',f'{nome} Você é o motivo do meu sorriso, é a razão de os meus pensamentos voarem para longe, é o que me motiva a sonhar! Obrigado por me trazer tanta felicidade em tão pouco tempo. Quero te pedir em namoro para garantir que tudo isto seja só o início da nossa história juntos! Namora comigo?',f'{nome} Nunca pensei que me apaixonaria tão rapidamente por alguém quanto me apaixonei por você. É difícil até de explicar, sinto que faltam palavras que possam transmitir tudo o que você tem me feito sentir! Sinto que está mais que na hora de avançarmos e começarmos a namorar! O que você me diz?',f'{nome} Amor, você é tão linda! O brilho dos seus olhos me faz mergulhar num mundo paralelo. Obrigado por estar comigo e por me acompanhar por todo este tempo que passou. O que você acha de começarmos a namorar?',f'{nome} Hoje eu tive um sonho tão bom com você! Nós estávamos juntos num fim de tarde e combinávamos de dar um passo na nossa relação. Eu pedia você em namoro e você aceitava com um sorriso tão lindo. O que acha de tornarmos esse sonho realidade?',f'{nome} Hoje eu tive um sonho tão bom com você! Nós estávamos juntos num fim de tarde e combinávamos de dar um passo na nossa relação. Eu pedia você em namoro e você aceitava com um sorriso tão lindo. O que acha de tornarmos esse sonho realidade?']

    return random.choice(frases)




def escolha(esc):
    if esc == 1:
        print('\nFico muito feliz que você tenha falado SIM! Você não vai se arrepender!')
    elif esc == 2:
        print('\nFico muito triste que você tenha falado NÃO! Mas vida que segue, nem te queria mesmo! kkkkkkkkk')


def op(opcao):
    if opcao == 1:
        from service import pedido_casamento
        pedido_casamento(input('Digite o nome da pessoa para quem você deseja fazer esse pedido de casamento: '))
    elif opcao == 2:
        from service import pedido_namoro
        pedido_namoro(input('Digite o nome da pessoa para quem você deseja fazer esse pedido de namoro: '))
    else:
        print('Ainda não fizemos a função para essa opção!')
