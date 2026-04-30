# criar um dicionario

aluno = {
    "nome" :"Ananda",
    "idade" : 16,
    "ano_escolar" : 3,
    "genero" : "feminino"
    }
#adicionar um campo/caracteristica

aluno["altura"] = 1.66

#editar um valor
aluno["ano_escolar"] = 2

#print(aluno)

#exibir os dados do dicionário
#items transforma o dicionario em uma lista
for chave, valor in aluno.items():
    print(f" {chave} - {valor} ")

