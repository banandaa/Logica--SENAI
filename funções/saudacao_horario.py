from datetime import datetime

def saudacao(nome) :
    if datetime.now().hour <= 5 :
        print(f'Boa madrugadaa!{nome}')
    elif datetime.now().hour > 5 and datetime.now().hour <= 12:
        print(f'Bom diaa! {nome}')
    elif datetime.now().hour >  12  and datetime.now().hour <= 19:
         print(f'Boa tardee! {nome}')
    else:
         print(f'Boa noitee!{nome}')
         
         
nome = str(input(' Olá, qual é seu nome?: '))

saudacao(nome)