opcoes = {"Calabresa", "Mussarela", "Frango", "Portuguesa"}
votos = {0, 0, 0, 0,}

validados = 0
invalidos = 0

print("= Enquetes = ")

while True:
 print("\nOpcoes:")

 for i in range(len(opcoes)):
    print()

    print("0 - Encerrar votacao")

    voto = int(input("Digite seu voto:"))

    if voto == 0:
        break
        if voto >=1 and voto <= len(opcoes):
            votos[voto - 1] += 1 
            validos += 1
            print ("Voto registrado!")

        else:
            invalidos += 1
    print = ("voto invalido:") 

print("\n= Apuracao =")

for i in range (len(opcoes)):
 print(opcoes[i], "-", votos[i], "votos")

 print("\nTotal de votos validados:", validados)
 print("\nTotal de votos invalidos:",invalidos )

 maior = votos[0]
 vencedor = opcoes[0]

for i in range(len(votos)):
 if votos[i] > maior:
  maior = votos[i]
  vencedora = opcoes[i]
  print("Opcao vencedora:", vencedora)