import random
from rich import print

print('\n--------------[blue] BEM VINDO AO PEDRA PAPEL TESOURA[/blue] --------------\n')

placar_jogador = 0
placar_bot = 0

while True:
    print('Digite 1 para [red]PEDRA[/red], 2 para [green]PAPEL[/green] ou 3 para [yellow]TESOURA[/yellow]: ')
    escolha = int(input(''))

    if escolha != 1 and escolha != 2 and escolha != 3:
        print('[bold red]Escolha um dos números pedidos![/bold red]')
        continue

    else:
        
        if escolha == 1:
            print('\nVoce escolheu [red]PEDRA[/red]')
        elif escolha == 2:
            print('\nVoce escolheu [green]PAPEL[/green]')
        elif escolha == 3:
            print('\nVoce escolheu [yellow]TESOURA[/yellow]')

        bot = random.randint(1, 3)
        if bot == 1:
            print('Bot escolheu [red]PEDRA[/red]\n')
        elif bot == 2:
            print('Bot escolheu [green]PAPEL[/green]\n')
        elif bot == 3:
            print('Bot escolheu [yellow]TESOURA[/yellow]\n')

        if escolha == bot:
            print('[bold yellow]Empatou, ninguém ganhou![/bold yellow]')
        elif (escolha == 1 and bot == 3) or (escolha == 2 and bot == 1) or (escolha == 3 and bot == 2):
            print('[bold green]Boa campeao, vc venceu![/bold green]\n')
            placar_jogador += 1
        else:
            print('[bold red]Bot venceu seu ruim![/bold red]\n')
            placar_bot += 1

        print(f'Partidas ganhas do BOT: [red]{placar_bot}[/red]   x  JOGADOR: [green]{placar_jogador}[/green]\n\n')

        if placar_jogador == 2:
            print('---------- VOCE [yellow]GANHOU[/yellow] ----------\n')

            novo_jogo = int(input('Digite 1 para continuar e 2 para não continuar: '))
            if novo_jogo != 1:
                break
            placar_jogador = 0
            placar_bot = 0
            
        elif placar_bot == 2:
            print('---------- VOCE [red]PERDEU[/red] ----------\n')

            novo_jogo = int(input('\nDigite 1 para continuar e 2 para não continuar: \n'))
            if novo_jogo != 1:
                break
            placar_jogador = 0
            placar_bot = 0
