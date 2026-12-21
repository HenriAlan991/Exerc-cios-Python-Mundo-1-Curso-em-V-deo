print("Bem Vindo ao Sistema de Aluguel de Carros!")

precoDia = 60
precoKm = 0.15

dias = int(input("Digite quantos dias você usou o carro alugado: "))
quilometros = float(input("Digite quantos Km foram rodados: "))

valorTotalDia = dias * precoDia
valorTotalKm = quilometros * precoKm

valorTotal = valorTotalDia + valorTotalKm

print(f"Você precisa pagar R${valorTotal:.2f}")