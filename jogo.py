def jogar(jogador, bot):
    if jogador == bot: #Caso de empate
        resultado = "Empate"

    elif jogador == "pedra" and bot == "tesoura" or \
        jogador == "papel" and bot == "pedra" or \
        jogador == "tesoura" and bot == "papel": #Vitória do jogador
        resultado = "Vitória do jogador"

    else: #Derrota do jogador
        resultado = "Derrota do jogador"

    print(f"\nVocê  X  Console \n{jogador} X {bot} = {resultado}")
    return resultado