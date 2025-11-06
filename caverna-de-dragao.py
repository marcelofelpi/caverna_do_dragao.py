# Define uma função chamada 'caverna_do_dragao' — é onde o jogo vai acontecer
def caverna_do_dragao():

    # Cria uma variável chamada 'opcao' e coloca o valor 0 nela
    # Usamos essa variável para guardar o número que o jogador digitar
    opcao = 0

    # Enquanto a opção for diferente de 6, o jogo continua rodando
    while opcao != 6:
        # Mostra o texto de abertura do jogo
        # O '\n' serve para pular uma linha e deixar o visual mais organizado
        print("\n======= CAVERNA DO DRAGÃO =======")
        print("BEM-VINDO À CAVERNA DO DRAGÃO")
        print("SEU PASSEIO DE MONTANHA-RUSSA NÃO FOI LEGAL")
        print("VOCÊ E SEUS AMIGOS ESTÃO EM UM MUNDO DIFERENTE")
        print("AGORA DEVERÃO LUTAR CONTRA O MAL")
        print("JOGUE O DADO E DESCUBRA SE CONSEGUIRÁ SAIR")
        print("ESCOLHA UM NÚMERO DE UM A SEIS")

        # O bloco 'try' tenta executar um comando que pode dar erro
        # Aqui, ele tenta ler um número digitado pelo usuário
        try:
            # 'input()' lê o que o jogador digita e retorna como texto (string)
            # 'int()' converte esse texto em um número inteiro
            opcao = int(input("Digite um número (1 a 6): "))

        # Caso o jogador digite algo que não seja número, o programa não trava
        # O 'except' captura o erro e mostra uma mensagem amigável
        except ValueError:
            print("Por favor, digite um número válido!")
            # 'continue' faz o programa voltar para o início do laço 'while'
            continue

        # Agora começamos a verificar qual número o jogador escolheu:
        if opcao == 1:
            print(
                "VOCÊ ESBARROU COM TIAMAT! AGORA DEVERÃO ENFRENTAR O DRAGÃO DE CINCO CABEÇAS!")

        elif opcao == 2:
            print(
                "VOCÊ ACHOU A PASSAGEM DE VOLTA PARA O SEU MUNDO, MAS O UNICÓRNIO CORRE PERIGO!")

        elif opcao == 3:
            print(
                "O MESTRE DOS MAGOS LHE PASSOU UMA MISSÃO QUE MOSTRARÁ O CAMINHO PARA CASA, E VOCÊ ACEITOU.")

        elif opcao == 4:
            print("VINGADOR ESTÁ COM UM MEMBRO DA SUA EQUIPE! ELE QUER SUAS ARMAS EM TROCA DO SEU AMIGO. RECUPERE SEU AMIGO SEM ENTREGAR AS ARMAS!")

        elif opcao == 5:
            print("VOCÊ SE TRANSFORMOU EM UM SAPO! AGORA DEVE CONCLUIR UMA MISSÃO PERIGOSA PARA VOLTAR A SER HUMANO.")

        elif opcao == 6:
            # Essa opção faz o jogador “vencer” o jogo, então o laço termina
            print("PARABÉNS! VOCÊ ACHOU O CAMINHO DE CASA!")

        else:
            # Caso o jogador digite um número fora de 1 a 6
            print("OPÇÃO INVÁLIDA! ESCOLHA UM NÚMERO DE 1 A 6.")

    # Quando o laço acaba (ou seja, o jogador escolhe 6), mostra a despedida
    print("\nObrigado por jogar! Volte sempre!")


# Aqui é onde o programa realmente começa
# Essa linha “chama” a função, ou seja, faz o jogo rodar
caverna_do_dragao()
