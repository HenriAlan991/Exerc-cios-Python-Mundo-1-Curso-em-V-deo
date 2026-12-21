cotacao = 3.67

saldoRea = float(input("Digite seu saldo em reais: "))
saldoDol = saldoRea / cotacao

print(f"Com {saldoRea:.2f} reais você consegue comprar {saldoDol:.2f} dolares australianos.")
