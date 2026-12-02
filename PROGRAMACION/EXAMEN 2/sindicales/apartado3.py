def masVotado():
    sindicatos = ["CCOO", "UGT", "CSIF", "USTEA"]
    votos = [120, 95, 80, 60]
    max = votos[0]
    for i in range(len(votos)):
        if max < votos[i]:
            max = votos[i]
    sindicatoMasVotado = max
    if sindicatoMasVotado == votos[0]:
        sindicato = sindicatos[0]
    elif sindicatoMasVotado == votos[1]:
        sindicato = sindicatos[1]
    elif sindicatoMasVotado == votos[2]:
        sindicato = sindicatos[2]
    elif sindicatoMasVotado == votos[3]:
        sindicato = sindicatos[3]
    return [sindicato,sindicatoMasVotado]

resultado = masVotado()
print("Sindicato mas votado:",resultado[0],"(",resultado[1],"votos)")