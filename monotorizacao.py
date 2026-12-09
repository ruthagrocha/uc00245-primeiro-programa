print("--- MONITORIZAÇÃO DE REDE ---")

perdidos = 0
recebidos = 0
soma = 0
minima = None
maxima = None

for i in range(1, 11):
    latencia = int(input(f"Amostra {i} - Latência em ms: "))

    while latencia < -1:
        print("Valor inválido. Tenta novamente.")
        latencia = int(input(f"Amostra {i} - Latência em ms: "))

    if latencia == -1:
        perdidos = perdidos + 1
    else:
        recebidos = recebidos + 1
        soma = soma + latencia

        if minima is None or latencia < minima:
            minima = latencia

        if maxima is None or latencia > maxima:
            maxima = latencia

taxa_perda = (perdidos / 10) * 100

print()
print("--- RELATÓRIO DE MONITORIZAÇÃO DE REDE ---")
print(f"Pacotes enviados: 10 | Perdidos: {perdidos} ({taxa_perda:.0f}%)")

if recebidos > 0:
    media = soma / recebidos
    variacao = maxima - minima

    print(f"Latência Mínima: {minima} ms")
    print(f"Latência Máxima: {maxima} ms")
    print(f"Latência Média: {media:.1f} ms")
    print(f"Variação da Latência: {variacao} ms")

    if taxa_perda > 20:
        estado = "CRÍTICO"
        motivo = "Taxa de perda superior a 20%"

    elif media > 150:
        estado = "CRÍTICO"
        motivo = "Latência média superior a 150 ms"

    elif variacao > 60:
        estado = "INSTÁVEL"
        motivo = f"Pico de variação detetado: {variacao} ms"

    elif 50 <= media <= 150:
        estado = "INSTÁVEL"
        motivo = "Latência média elevada"

    elif perdidos > 0:
        estado = "INSTÁVEL"
        motivo = "Foram detetadas perdas de pacotes"

    else:
        estado = "SAUDÁVEL"
        motivo = "Ligação estável e sem perdas"

else:
    print("Latência Mínima: Indisponível")
    print("Latência Máxima: Indisponível")
    print("Latência Média: Indisponível")

    estado = "CRÍTICO"
    motivo = "Todos os pacotes foram perdidos"

print(f"Estado da Ligação: {estado} ({motivo})")
print("------------------------------------------")