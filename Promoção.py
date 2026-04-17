# Lendo a idade
idade = int(input("Digite o valor da compra: R$ "))
clientevp = input("Você é cliente VIP? (s/n): ")

# Verificando a condicao
if idade > 100 or clientevp == "s":
    print("Parabéns! Você ganhou FRETE GRÁTIS!")  
else:
    print("Você não tem direito a FRETE GRÁTIS!")