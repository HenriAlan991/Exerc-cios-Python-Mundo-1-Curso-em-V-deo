largura = float(input("Digite a largura em metros da parede: "))
altura = float(input("Digite a altura em metros da parede: "))

area = largura * altura
litrosNecessarios = area / 2

print(f"A Parede de {largura:.1f} metros de largura e {altura:.1f} metros de altura tem como area: {area:.1f} metros quadrados.")
print(f"Você precisa comprar {litrosNecessarios:.1f} litros de tinta para pintar sua parede de {area:.1f} metros quadrados.")