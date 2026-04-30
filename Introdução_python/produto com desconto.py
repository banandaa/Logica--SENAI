introducao=print(f"Olá, seja Bem-vindo ao sistema de produtos da loja Victoria's Secrets, siga as intruções abaixo para continuar seu desconto..")

produto= str(input('Qual produto você deseja comprar?') )
          
preco=float(input('Qual o preço de seu produto?') )
             
str(input(f'Está pronto(a) para concluir sua compra?') )

calculo_produto =preco / 20

resultado=  preco-calculo_produto

print(F'esse produto está com 5% de desconto! O preço diminuiu { calculo_produto} :)')

print(F'Seu preço final foi de {resultado}, Obrigada pela preferência.')


