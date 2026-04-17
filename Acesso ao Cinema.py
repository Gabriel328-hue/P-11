# Lendo idade e se tem carteirinha de estudante
idade = int(input("Digite sua idade: "))
carteirinha = input("Você tem carteirinha de estudante? (s/n): ")

# Precisa ter MAIS de 18 anos E altura MAIOR que 1.60
if idade >= 12 and carteirinha == "s":
    print("Entrada permitida com meia-entrada!")
else:
    print("Entrada permitida somente com ingresso inteiro")