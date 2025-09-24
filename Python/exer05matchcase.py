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

pedido = int(input("Digite o seu pedido: "))

def cardapio(pedido):
    match pedido:
        case 1:
            return" o Hot Dog custa R$11,20"
        case 2:
            return " o Hamburguer custa R$16,60"
        case 3:
            return " o Cheeseburguer custa R$22,00"
        case 4:
            return " o Refrigerante em lata custa R$8,00"
        case 5:
            return " as batatas fritas custam R$32,50"
        case 6:
            return " o misto quente custa R$13,00"
        case 7:
            return " os sucos naturais custam R$8,00"
        case _:
            return " o pedido é inválido"
                   
print(nome,cardapio(pedido))