from jogo import jogar #Chama o jogo
from adversarios import mimico, ocimim, rei, perdedor, emotivo #Puxa cada um dos oponentes
import random #Baixa o random

lista = ["pedra", "papel", "tesoura"] #Opções de escolha
bot = random.choice(lista) #Escolha do Bot

adversario = ["Mímico", "ocimíM", "Rei", "Perdedor", "Emotivo"] #Opções de adversários
inimigo = random.choice(adversario) #Seleciona quem será seu oponente

#inimigo = "Sua Escolha" #Modo teste

pontuação_jogador = 0; pontuação_bot = 0 #Pontuações

def verificação():
    escolha = input("Escolha 'pedra', 'papel' ou 'tesoura': ").lower()
    while escolha not in lista:
        print("Opção inválida ou com erro de digitação")
        escolha = input("Faça sua nova escolha: ").lower()
    return escolha #Devolve o valor válido

for rodada_atual in range(5): #5 rodadas para entender quem é seu oponente
    print(f"{rodada_atual + 1}ª rodada:")
    jogador = verificação()

    resultado = jogar(jogador, bot) #Recebimento do resultado
    if resultado == "Vitória do jogador":
        pontuação_jogador += 1
    elif resultado == "Derrota do jogador":
        pontuação_bot += 1
    print(f"  {pontuação_jogador}   X   {pontuação_bot} \n")

    #Cada opção de adversário
    if inimigo == "Mímico":
        bot = mimico(jogador)

    elif inimigo == "ocimíM":
        bot = ocimim(bot, lista, rodada_atual)
        
    elif inimigo == "Rei":
        bot = rei(jogador)

    elif inimigo == "Perdedor":
        bot = perdedor(jogador)

    elif inimigo == "Emotivo":
        bot = emotivo(jogador, pontuação_bot, pontuação_jogador)
    
print(f"Seu oponente era: {inimigo}")
print(f"\nVocê  X  {inimigo} \n  {pontuação_jogador}   X   {pontuação_bot}")