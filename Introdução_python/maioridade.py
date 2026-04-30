#Maioridade
ano_atual=2026

ano_nascimento = int(input('Adicione sua ano de nascimento: '))

calculo = ano_atual -  ano_nascimento

if calculo>=18:
    print('Você é maior de idade!! :)')
else:
    print('Você não é maior de idade!')