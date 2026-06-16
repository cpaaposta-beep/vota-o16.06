opcoes = ["Calabresa", "Mussarela", "Frango", "Portuguesa"]
votos = [0, 0, 0, 0]

validados = 0
invalidos = 0

print("= Enquete =")

while True:
    print("\nOpcoes:")

    for i in range(len(opcoes)):
        print(str(i + 1) + " - " + opcoes[i])

    print("0 - Encerrar votacao")

    voto = int(input("Digite seu voto: "))

    if voto == 0:
        break
    else:
        if voto >= 1 and voto <= len(opcoes):
            votos[voto - 1] += 1
            validados += 1
            print("Voto registrado!")
        else:
            invalidos += 1
            print("Voto invalido!")

print("\n= Apuracao =")

for i in range(len(opcoes)):
    print(opcoes[i], "-", votos[i], "votos")

print("\nTotal de votos validados:", validados)
print("Total de votos invalidos:", invalidos)

maior = votos[0]
vencedora = opcoes[0]

for i in range(len(votos)):
    if votos[i] > maior:
        maior = votos[i]
        vencedora = opcoes[i]

print("Opcao vencedora:", vencedora)

