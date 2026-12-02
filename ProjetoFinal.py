from time import sleep

from lib.menu import menuprincipal, cabecalho

from lib.arquivo import (
    adicionarveiculo,
    listarveiculos,
    salvardados,
    lerdados,
    buscarveiculo,
    atualizarveiculo,
    removerveiculo,
    realizaraluguel,
    listardisponiveis,
    devolverveiculo,
    listaralugados,
    estatisticasfrota
    )

veiculos= []
cont = lerdados (veiculos)

while True:
    opc= menuprincipal()

    if opc == 1:
        cabecalho('Cadastrar Novo Veículo')
        
        id = cont
        marca = str(input('1 - Marca: ')).strip().capitalize()
        modelo = str(input('2 - Modelo: ')).strip().capitalize()
        ano = int(input('3 - Ano: '))
        placa = str(input('4 - Placa: ')).strip().upper()
        cor = str(input('5 - Cor: ')).strip().capitalize()
        valordiaria = float(input('6 - Valor da Diária: R$ '))
        disponivel = True

        adicionarveiculo(veiculos, id, marca, modelo, ano, placa, cor, valordiaria, disponivel)

        cont += 1


    elif opc == 2:
        cabecalho ('Busca de Veículos')

        busca = int(input('· Digite o código do veículo: '))
        buscarveiculo(veiculos, busca)
        sleep(5)


    elif opc == 3:
        cabecalho('Veículos Disponíveis')
        
        listarveiculos(veiculos)
        sleep(5)


    elif opc == 4:
        cabecalho('Remover Veículo')
        busca = int(input('· Digite o código do veículo: '))
        removerveiculo(veiculos, busca)


    elif opc == 5:
        cabecalho('Atualizar Veículo')
        
        busca = int(input('· Digite o código do veículo: '))
        
        if buscarveiculo(veiculos, busca):
            
            marca = input("1 - Marca: ")
            modelo = input("2 - Modelo: ")
            ano = int(input("3 - Ano: "))
            placa = input("4 - Placa: ")
            cor = input("5 - Cor: ")
            
            valordiaria = float(input("6 - Valor da Diária: R$ "))
            
            atualizarveiculo(veiculos, busca, marca, modelo, ano, placa, cor, valordiaria)
            
            if atualizarveiculo(veiculos, busca, marca, modelo, ano, placa, cor, valordiaria):
                print("Veículo atualizado com sucesso!")
            
            else:
                print("Não foi possível atualizar o veículo!")


    elif opc == 6:
        cabecalho('Alugar Veículo')
        print("Veículos disponíveis:")
        print()
        
        if listardisponiveis (veiculos):
            
            busca = int(input('· Digite o código do veículo: '))
            realizaraluguel(veiculos, busca)

        print()
        sleep(5)


    elif opc == 7:
        cabecalho('Devolver Veículo')
        print("Veículos alugados:")
        print()
        
        if listaralugados (veiculos):
            
            busca = int(input('· Digite o código do veículo: '))
            devolverveiculo (veiculos, busca)
        
        print()
        sleep(5)


    elif opc == 8:
        cabecalho('Estatísticas da Frota')
        estatisticasfrota(veiculos)
        sleep(5)

        
    elif opc == 9:
        cabecalho('Carregar e Salvar')
        
        salvardados(veiculos, cont)
        print('Dados salvos com sucesso!')
        sleep(5)
    
    elif opc == 0:
        print('Saindo Do Sistema...')
        
        salvardados(veiculos, cont)
        
        sleep(1)
        break
    
    
    else:
        print('Erro! Código Inválido')
        sleep(1)