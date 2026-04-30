#aposentadoria
from  funcoes  import calcular_idade_try
femenino=62
masculino= 65
ano_atual= 2026

#Para impprtar fuções esternas precisamos usar import
#from arquivo nome_das_funcoes

idade = calcular_idade_try()

sexo= str(input('Qual seu gênero? (Masculino ou Feminino):'))

if sexo  ==  'Masculino'  and  idade >=  65:
        print('Você pode se apostentar!')
        
elif sexo == 'Feminino'  and idade >= 62:
        print('Você pode se aposentar!')

else:
    print('Você não pode se aposentar!')
    

        

    