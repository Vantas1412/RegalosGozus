import random

familia = ["Heber", "Aaron", "Dama", "Seve", "Gerson"]

regala_anterior = {
    "Heber": "Aaron",
    "Dama": "Seve",
    "Seve": "Gerson",
    "Aaron": "Heber",
    "Gerson": "Dama"
}

while True:
    mezclado = familia[:]
    random.shuffle(mezclado)

    valido = True
    asignacion = {}

    for i in range(len(familia)):
        giver = familia[i]
        receiver = mezclado[i]

        if giver == receiver or regala_anterior[giver] == receiver:
            valido = False
            break

        asignacion[giver] = receiver

    if valido:
        break

print(asignacion)
