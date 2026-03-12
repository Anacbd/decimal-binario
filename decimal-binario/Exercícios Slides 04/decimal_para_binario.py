def decimal_para_binario(numero):
    if numero == 0:
        return "0"
        
    binario = ""

    while numero > 0:
        resto = numero % 2
        binario = str(resto) + binario
        numero = numero // 2
        
    return binario

    #Programa principal
    while True:
        entrada = input("Digite um númerio inteiro:")

        if not entrada.isdigit():
            print("Digite apenas números positivos.")
            continue
        
        numero = int(etrada)
        resultado = decimal_para_binario(numero)

        print("Valor em binário:", resultado)

        opcao = input("Deseja calcular novamente? (s/n):").lower()
        if opcao != 's':
            break