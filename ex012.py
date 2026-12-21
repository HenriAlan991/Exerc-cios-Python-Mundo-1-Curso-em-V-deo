x = float(input("Digite o preço do produto: "))
while True:
    d = float(input("Digite a porcentagem do desconto: "))
    
    if d > 0 and d < 100:
        break
    else:
        print("Digite um valor de desconto válido!")
        continue
    
    

y = ((100 - d) * x)/100

print(f"Seu produto custa R$ {x:.2f}, com o desconto de {d:.0f}%, ele passa a custar R$ {y:.2f}")