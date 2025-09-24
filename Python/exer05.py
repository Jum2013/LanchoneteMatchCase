hotdog01 = 11.20
hamburguer02 = 16.60
cheeseburguer03 = 22.00
refrigerantelata04 = 8.00
batatafrita05 = 32.50
mistoquente06 = 13.00
suconatural07 = 8.00
total = 0

nome =(input("Digite seu nome: "))

print("Olá",nome,", bem vindo a DeliciososLanches este é o nosso menu")
print("01-HotDog = 11,20")
print("02-Hamburguer = 16,60")
print("03-Cheeseburguer = 22,00")
print("04-Refrigerante em lata = 8,00")
print("05-Batatas Fritas = 32,50")
print("06-Misto Quente = 13,00")
print("07-Sucos Naturais = 8,00")
print("Por favor informe seu pedido")


qtd = int(input("Digite a quantidade de pedido01: "))
total += qtd*hotdog01

qtd = int(input("Digite a quantidade de pedido02: "))
total += qtd*hamburguer02

qtd = int(input("Digite a quantidade de pedido03: "))
total += qtd*cheeseburguer03

qtd = int(input("Digite a quantidade de pedido04: "))
total += qtd*refrigerantelata04

qtd = int(input("Digite a quantidade de pedido05: "))
total += qtd*batatafrita05

qtd = int(input("Digite a quantidade de pedido06: "))
total += qtd*mistoquente06

qtd = int(input("Digite a quantidade de pedido07: "))
total += qtd*suconatural07

print(f'{nome}, o seu total foi de R${total:.2f} reais')