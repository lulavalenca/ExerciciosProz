# Leitura da entrada: preço e código de promoção
entrada = input().strip()
preco_str, codigo_promocao = entrada.split()

# Conversão do preço para float
preco = float(preco_str)

# Cálculo do preço final
if codigo_promocao == "S":
    preco_final = preco * 0.90
else:
    preco_final = preco

# Exibe o valor final com duas casas decimais
print(f"{preco_final:.2f}")