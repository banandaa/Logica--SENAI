#cinema

nascimento = int(input('Digite o ano de seu nascimento: '))
ano_atual = 2026
idade= ano_atual - nascimento
estudante= str(input('Você é estudante? Tem a carteirinha?'))

if estudante == 'sim' or idade >= 60:
        print('Você pagará 50% do preço do ingresso do filme..')
else:
        print('Você pagará o preço normal do ingresso..')
        
        
