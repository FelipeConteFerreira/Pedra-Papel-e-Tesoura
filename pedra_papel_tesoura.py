import random

escolha = "pedra", "papel", "tesoura"

escolha_jogador = input("Escolha entre pedra, papel e tesoura: ")
escolha_computador = random.choice(escolha)

print(f'Voce escolheu {escolha_jogador} ')
print(f'Computador escolheu {escolha_computador} ')

if (escolha_jogador == "pedra" and escolha_computador == "tesoura") or \
    (escolha_jogador == "papel" and escolha_computador == "pedra") or \
    (escolha_jogador == "tesoura" and escolha_computador == "pedra"):
    print("Voce ganhou!")
    
elif escolha_jogador == escolha_computador:
    print("EMPATE!")

else:
    print("Voce perdeu!")