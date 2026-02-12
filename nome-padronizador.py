with open("nomes_ficticios.txt", "r", encoding='utf-8')as nomes:
    nomes_ficticios = nomes.readlines()
    
with open("nomes_padronizados.txt", "w", encoding="utf-8") as saida:
    for nome in sorted (nomes_ficticios, key=str.lower):
        saida.write(nome.lower( ))
    