peso = float(input('Digite seu peso: '))
altura = float(input('Digite sua altura em metro: '))

massa = peso/altura**2

if(massa < 26):
    print(f'Sua massa corporal é de {massa:.2f} Normal')
elif(massa >= 26 and massa < 30):
    print(f'Sua massa corporal é de {massa:.2f} Obeso')
else:
    print(f'Sua massa corporal é de {massa:.2f} Obeso Mórbido')