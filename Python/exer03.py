p1 = float(input('Digite a nota da prova 1: '))
p2 = float(input('Digite a nota da prova 2: '))
p3 = float(input('Digite a nota da prova 3: '))

media = (p1+p2+p3)/3

if(media >= 6):
    print(f'Sua média foi {media:.2f} aprovado')
else:
    print(f'Sua média foi {media:.2f} reprovado')