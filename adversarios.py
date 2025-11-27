import random #Baixa o random

def mimico(jogador): #Copia a jogada do jogador
    return jogador

def ocimim(bot, lista, rodada):
    if rodada % 2 == 0:
        return bot #Repete a própria jogada em turnos pares
    else:
        return random.choice(lista)
    
def rei(jogador): #Joga o que teria ganhado na última rodada
    if jogador == "pedra":
        return "papel"
    elif jogador == "papel":
        return "tesoura"
    elif jogador == "tesoura":
        return "pedra"

def perdedor(jogador): #Joga o que teria perdido na última rodada
    if jogador == "pedra":
        return "tesoura"
    elif jogador == "papel":
        return "pedra"
    elif jogador == "tesoura":
        return "papel"
    
def emotivo(jogador, pontuação_bot, pontuação_jogador):
    if pontuação_bot > pontuação_jogador: #Se estiver ganhando joga como rei
        return rei(jogador)
    else: #Se estiver perdendo ou empatato joga como perdedor
        return perdedor(jogador)