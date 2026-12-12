import random


def titulo(txt):
    print('\033[31m='*80)
    print(txt.center(80))
    print('='*80)


def escolha_frases_casamento(nome):
   frases_casamento = [f'{nome} Quando o meu caminho cruzou com o seu, senti algo completamente novo. Eu te amo e quero muito continuar essa história ao seu lado. Casa comigo?',f'{nome} Você é lar, é proteção, é música, é poesia, é vendaval... é minha futura esposa?',f'{nome} A vida sem você não tem nenhum sentido porque você me completa com tudo o que é bom. Aceita se casar comigo?',f'{nome} Não sei se você se recorda, mas eu tinha tanto receio no início. Não quis me abrir rápido, tive dúvidas se o nosso sentimento era recíproco e acabei por me aproximar sempre com cautela. Mas você desafiou tudo isso e permitiu que o meu coração encontrasse a segurança que sempre pediu. Eu te amo tanto! Hoje me sinto preparado para te chamar para um próximo passo: quer casar comigo?']

   return random.choice(frases_casamento)



def escolha_frases_namoro(nome):
    frases = [f'{nome} Algumas pessoas entram nas nossas vidas de surpresa. Você entrou na minha num momento em que eu não estava esperando nada. Mas, depois de ter entrado, me fez pensar em como aguentei viver tanto tempo sem você. Aceita namorar comigo?',f'{nome} Você é o motivo do meu sorriso, é a razão de os meus pensamentos voarem para longe, é o que me motiva a sonhar! Obrigado por me trazer tanta felicidade em tão pouco tempo. Quero te pedir em namoro para garantir que tudo isto seja só o início da nossa história juntos! Namora comigo?',f'{nome} Nunca pensei que me apaixonaria tão rapidamente por alguém quanto me apaixonei por você. É difícil até de explicar, sinto que faltam palavras que possam transmitir tudo o que você tem me feito sentir! Sinto que está mais que na hora de avançarmos e começarmos a namorar! O que você me diz?',f'{nome} Amor, você é tão linda! O brilho dos seus olhos me faz mergulhar num mundo paralelo. Obrigado por estar comigo e por me acompanhar por todo este tempo que passou. O que você acha de começarmos a namorar?',f'{nome} Hoje eu tive um sonho tão bom com você! Nós estávamos juntos num fim de tarde e combinávamos de dar um passo na nossa relação. Eu pedia você em namoro e você aceitava com um sorriso tão lindo. O que acha de tornarmos esse sonho realidade?',f'{nome} Hoje eu tive um sonho tão bom com você! Nós estávamos juntos num fim de tarde e combinávamos de dar um passo na nossa relação. Eu pedia você em namoro e você aceitava com um sorriso tão lindo. O que acha de tornarmos esse sonho realidade?']

    return random.choice(frases)




def frases_encontro(nome):
    frases = [f'{nome} Tem algo em você que me deixa curioso. Aceita sair comigo para eu descobrir o quê',f'{nome} Gostei muito de conversar com você. Vamos sair um dia desses?',f'{nome} Queria te ver de novo. Quando podemos marcar?',f'{nome} Acho que a gente combina. Vamos testar isso num encontro?',f'{nome} Precisamos resolver uma dúvida: somos ou não somos um ótimo match? Encontro para investigar?',f'{nome} Prometo não te sequestrar… só te levar para um café. Topa?',f'{nome} Se eu te chamar para sair, qual é a chance de você dizer sim? (Aceito porcentagens altas.)',f'{nome} Gosto da sua companhia. Gostaria de te convidar para jantar.',f'{nome} Eu sei que a gente se dá bem. Que tal um encontro para confirmar isso?',f'{nome} Eu não sou bom com palavras, mas sou bom com ações. Vamos sair para eu te mostrar?']

    return random.choice(frases)




def escolha(esc):
    if esc == 1:
        print('\nFico muito feliz que você tenha falado SIM! Você não vai se arrepender!\n')
    elif esc == 2:
        print('\nFico muito triste que você tenha falado NÃO! Mas vida que segue, nem te queria mesmo! kkkkkkkkk\n')




def op(opcao):
    if opcao == 1:
        from service import pedido_casamento
        nome = input('Digite o nome da pessoa para quem você deseja fazer esse pedido de casamento: ')
        pedido_casamento(nome.strip())

    elif opcao == 2:
        from service import pedido_namoro
        nome = input('Digite o nome da pessoa para quem você deseja fazer esse pedido de Namoro: ')
        pedido_namoro(nome.strip())
    elif opcao == 3:
        from service import pedido_encontro
        nome = input('Digite o nome da pessoa para quem você deseja fazer esse pedido de Encontro: ')
        pedido_encontro(nome.strip())
    else:
        print('Opção inválida!')
