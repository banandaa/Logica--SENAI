import time

time.sleep(1)

print(f"Olá, seja bem-vindo ao sistema de inscrições para o evento da Escola Sesi 237!")
 
time.sleep(1)


lista_nomes = []

opcao = ' '
while opcao != '0' :
    print(f"Escolha a opção a seguir:")
    print(" ")
    time.sleep(1)
    print('[1] - Cadastrar nome')
    time.sleep(1)
    print('[2] - Exibir o total de inscrições')
    time.sleep(1)
    print('[3] - Exibir a lista de nomes em ordem alfabética')
    time.sleep(1)
    print('[4] - Consultar nome')
    time.sleep(1)
    print('[5] - Concluir cadastros')
    time.sleep(1)
    
    opcao = input(f"Digite sua escolha(ex:3) ")

    if opcao == "1" :
        while True:
            
            adicionar = input(f"Adicione o nome para concluir o cadastro: ")
            if adicionar in lista_nomes:
                print("Esse nome já está na lista! adicione outro nome, ou conclua o cadastro")
                print(" ")
                
            else:
                lista_nomes.append(adicionar.capitalize())
                time.sleep(1)
                print(f"O nome foi adicionado com sucesso.")
                break 
                print(" ")
            
    elif opcao == "2" :
        quantidade = len(lista_nomes)
        time.sleep(1)
        print(f"A quantidade de nomes cadastrados é {quantidade}")
        print(" ")
        
    elif opcao == "3":
        lista_nomes.sort()
        print("Lista de incritos:")
        for n, lista_nome in enumerate (lista_nomes):
            print(f"{n+1}-{lista_nome}")
            time.sleep(1)
            print(" ")
    
    elif opcao == "4":
        consultar_nome = input("Adicione o nome que você quer consultar: ")
        if consultar_nome in lista_nomes:
            certificar01 = input("Nome encontrado! Deseja removê-lo? (sim/não) ")
            if certificar01 == "sim" :
               lista_nomes.remove(consultar_nome)
               print("O nome foi removido com sucesso.")
               print(" ")
               
            if certificar02 == "não" :
                print("Ok, escolha uma opção.")
                print(" ")
                
                
        elif consultar_nome not in lista_nomes:
           certificar02 = input("Nome não encontrado. Deseja adicioná-lo? (sim/não) ")
           
           if certificar02 == "sim" :
                lista_nomes.append(adicionar)
                print(f"Os nome foi adicionado com sucesso.")
                print(" ")
                
           if certificar02 == "não" :
                print(f"Ok, escolha uma opção.")
                print(" ")
                
    elif opcao == "5" :
        print("Você concluiu o cadastro para o evento, obrigado.")
        break            
        
    
        
        
        
