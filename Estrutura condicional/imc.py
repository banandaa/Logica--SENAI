def exibir_imc () :
    peso = float(input('Digite seu peso corporal:') )
    altura = float(input('Digite sua altura: ') )
    imc = peso / (altura * altura)
    if imc <= 18.5:
        print(f'O índice de massa corporal do seu corpo é baixa, você é magro(a).')
    elif imc >= 18.5 and imc < 24.9:
        print(f'O índice de massa corporal do seu corpo é normal, você é saudável.')
    elif imc >= 25 and imc <= 29.9:
        print(f'O índice de massa corporal é um pouco alta, você está em sobrepeso.')
    elif imc >= 30:
        print(f'O índice de massa corporal é alta, você é obeso(a).')
    
exibir_imc()
