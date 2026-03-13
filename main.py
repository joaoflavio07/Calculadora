import math

while True:

    print("\nEscolha a operação:")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Porcentagem")
    print("6 - Raiz quadrada")

    print ()

    operacao = input("Digite o número da operação desejada: ")

    try:

        if operacao == "6":
            numero1 = float(input("Digite o número: "))

            if numero1 < 0:
                print("Erro: não existe raiz quadrada de número negativo.")
            else:
                resultado = math.sqrt(numero1)
                print(f"Resultado da raiz quadrada: {resultado:.2f}")

        else:

            numero1 = float(input("Digite o primeiro número: "))
            numero2 = float(input("Digite o segundo número: "))

            if operacao == "1":
                resultado = numero1 + numero2
                print(f"Resultado da soma: {resultado}")

            elif operacao == "2":
                resultado = numero1 - numero2
                print(f"Resultado da subtração: {resultado}")

            elif operacao == "3":
                resultado = numero1 * numero2
                print(f"Resultado da multiplicação: {resultado}")

            elif operacao == "4":

                if numero2 != 0:
                    resultado = numero1 / numero2
                    print(f"Resultado da divisão: {resultado}")
                else:
                    print("Erro: divisão por zero.")

            elif operacao == "5":
                resultado = (numero1 / 100) * numero2
                print(f"{numero1}% de {numero2} = {resultado}")

            else:
                print("Operação inválida.")

    except ValueError:
        print("Erro: digite apenas números.")

    continuar = input("\nDeseja fazer outro cálculo? (s/n): ")

    if continuar.lower() != "s":
        print("Calculadora encerrada.")
        break