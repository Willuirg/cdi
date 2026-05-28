#Código voltado para educação financeira
while True:
    print("==Programa de educação financeira==")
    print("Selecione uma das opções abaixo.")
    print("1 - Juros Simples")
    print("2 - Juros Compostos")
    print("3 - Montante de um investimento no CDI")
    print("4 - Sair do programa")
    escolha = int(input("Digite o número da opção desejada: "))
    if escolha == 1:
        print("Esse é um código simples para calcular os juros simples.")
        capital = float(input("Digite o valor do capital investido: "))
        taxa = float(input("Digite o valor da taxa em %: "))
        tempojs = int(input("Digite o valor do tempo em meses ou anos: "))
        juros = capital * (taxa/100) * tempojs
        print("O valor dos juros simples será de R$", round(juros,2))
    elif escolha == 2:
        print("Esse é um código simples para calcular os juros compostos.")
        capital2 = float(input("Digite o valor do capital investido: "))
        taxa2 = float(input("Digite o valor da taxa em %: "))
        tempojc = int(input("Digite o valor do tempo em meses ou anos: "))
        montante2 = capital2 * (1 + (taxa2/100))**tempojc
        print("O valor do montante com juros compostos será de R$", round(montante2,2))
    elif escolha == 3:
        print("Esse é um código simples para calcular o montante de um investimento no CDI.")
        capital = float(input("Digite o valor do capital investido: "))
        taxa = float(input("Digite a taxa do CDI (em %): "))
        tempo = int(input("Digite o tempo do investimento (em meses): "))
        montante = capital * (1 + (taxa/100))**(tempo/12)
        print("O montante do investimento no CDI será de R$", round(montante, 2))
    elif escolha == 4:
        break
    else:
        print("Opção inválida. Por favor, selecione uma opção válida.")