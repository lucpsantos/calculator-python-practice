historico = []

while True:
    print("\n ============== Calculadora ==============")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Histórico")
    print("6 - Sair")

    opcao_menu = input("Selecione a operação desejada: ").strip()

    if opcao_menu in ["1", "2", "3", "4"]:
        try:
            numero_1 = float(input("Digite o primeiro número: "))
            numero_2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Erro: digite apenas números!")
            continue

        if opcao_menu == "1":
            resultado = numero_1 + numero_2
            print(f"Resultado: {resultado}")
            historico.append(f"{numero_1} + {numero_2} = {resultado}")

        elif opcao_menu == "2":
            resultado = numero_1 - numero_2
            print(f"Resultado: {resultado}")
            historico.append(f"{numero_1} - {numero_2} = {resultado}")

        elif opcao_menu == "3":
            resultado = numero_1 * numero_2
            print(f"Resultado: {resultado}")
            historico.append(f"{numero_1} * {numero_2} = {resultado}")

        elif opcao_menu == "4":
            if numero_2 == 0:
                print("Erro: divisão por zero!")
            else:
                resultado = numero_1 / numero_2
                print(f"Resultado: {resultado}")
                historico.append(f"{numero_1} / {numero_2} = {resultado}")

    elif opcao_menu == "5":
        if historico:
            print("\n Histórico de operações:")
            for item in historico:
                print(item)
        else:
            print("Nenhuma operação realizada ainda.")

    elif opcao_menu == "6":
        print("Programa encerrado.")
        break

    else:
        print("Operação inválida! Tente novamente.")