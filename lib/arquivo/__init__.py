def adicionarveiculo(veiculos, id, marca, modelo, ano, placa, cor, valordiaria, disponivel ):
    
    veiculo = { 'Id': id,
                'Marca': marca,
                'Modelo': modelo,
                'Ano': ano ,
                'Placa': placa ,
                'Cor': cor ,
                'ValorDiaria': valordiaria ,
                'Disponivel': disponivel }
    
    veiculos.append(veiculo)


def buscarveiculo (veiculos, busca):
    
    for veiculo in veiculos:
        
        if veiculo ['Id'] == busca:
            
            print(f' - Id = {veiculo['Id']}')
            print(f' - Marca = {veiculo['Marca']} ')
            print(f' - Modelo = {veiculo['Modelo']} ')
            print(f' - Ano = {veiculo['Ano']} ')
            print(f' - Placa = {veiculo['Placa']} ')
            print(f' - Cor = {veiculo['Cor']} ')
            print(f' - Valor Diária = R$ {veiculo['ValorDiaria']} ')
            print(f' - Disponível = {veiculo['Disponivel']}\n ')
            return True
    
    print('Veículo não Encontrado. ')
    return False


def listarveiculos(veiculos):
    
    for veiculo in veiculos:
        
        print(f' - Id = {veiculo['Id']}')
        print(f' - Marca = {veiculo['Marca']} ')
        print(f' - Modelo = {veiculo['Modelo']} ')
        print(f' - Ano = {veiculo['Ano']} ')
        print(f' - Placa = {veiculo['Placa']} ')
        print(f' - Cor = {veiculo['Cor']} ')
        print(f' - Valor Diária = R$ {veiculo['ValorDiaria']} ')
        print(f' - Disponível = {veiculo['Disponivel']}\n ')
    
    print()


def atualizarveiculo(veiculos, busca, marca, modelo, ano, placa, cor, valordiaria):
    
    for veiculo in veiculos:
        
        if veiculo['Id'] == busca:
            veiculo['Marca'] = marca
            veiculo['Modelo'] = modelo
            veiculo['Ano'] = ano
            veiculo['Placa'] = placa
            veiculo['Cor'] = cor
            veiculo['ValorDiaria'] = valordiaria
            return True
    
    print()
    return False


def removerveiculo(veiculos, busca):
    
    for veiculo in veiculos:
        
        if veiculo ['Id'] == busca:
            veiculos.remove(veiculo)
            print("Veículo removido com sucesso!")
            print()
            break


def listardisponiveis (veiculos):
    
    achou = False
    
    for veiculo in veiculos:
        
        if veiculo ['Disponivel']:
            
            print(f' - Id = {veiculo['Id']}')
            print(f' - Marca = {veiculo['Marca']} ')
            print(f' - Modelo = {veiculo['Modelo']} ')
            print(f' - Ano = {veiculo['Ano']} ')
            print(f' - Cor = {veiculo['Cor']} ')
            print(f' - Valor Diária = R$ {veiculo['ValorDiaria']} ')
            print()
            achou = True
    
    if not achou:
        
        print('Nenhum Veículo Disponivel no momento.')
    
    return achou

def realizaraluguel (veiculos, busca):
    
    for veiculo in veiculos:
        
        if veiculo ['Id'] == busca:
            
            if veiculo ['Disponivel']:
                
                dias = int(input(' - Dias de aluguel: '))

                while dias < 0:
                    print('Quantidade de dias inválida!')
                    dias = int(input(' - Dias de aluguel: '))

                precoFinal = veiculo['ValorDiaria'] * dias

                print()
                print('----- RESUMO DO ALUGUEL -----')
                print(f' - Veículo: {veiculo['Marca']} {veiculo['Modelo']}')
                print(f' - Valor da diária: R$ {veiculo['ValorDiaria']:.2f}')
                print(f' - Dias de aluguel: {dias}')
                print(f' - Valor final: R$ {precoFinal:.2f}')

                print()
                confirmar = str(input('Confirmar o aluguel? [S/N] ')).strip().upper()

                if confirmar == 'S':
                    veiculo ['Disponivel'] = False
                    print('Aluguel realizado com sucesso!')

                else:
                    print('Aluguel cancelado!')
            
            else:
                
                print('Veículo indisponível! Tente novamente.')
            return
    
    print('Veículo não encontrado! Tente novamente.')


def listaralugados (veiculos):
    
    achou = False
    
    for veiculo in veiculos:
        
        if not veiculo['Disponivel']:
            
            print(f' - Id = {veiculo['Id']}')
            print(f' - Marca = {veiculo['Marca']} ')
            print(f' - Modelo = {veiculo['Modelo']} ')
            print(f' - Ano = {veiculo['Ano']} ')
            print(f' - Cor = {veiculo['Cor']} ')
            print(f' - Valor Diária = R$ {veiculo['ValorDiaria']} ')
            print()
            achou = True
    
    if not achou:
        
        print('Nenhum veículo alugado no momento.')
    
    return achou


def devolverveiculo (veiculos, busca):
    
    for veiculo in veiculos:
        
        if veiculo['Id'] == busca:
            
            if not veiculo['Disponivel']:
                
                veiculo['Disponivel'] = True
                print('Veículo devolvido com sucesso!')
            
            else:
                
                print('Este veículo já está disponível, não foi alugado.')
            return
    
    print('Veículo não encontrado! Tente Novamente.')


def estatisticasfrota (veiculos):
    
    total = len(veiculos)
    disponiveis = 0
    alugados = 0
    valortotal = 0

    for veiculo in veiculos:

        if veiculo['Disponivel']:
            disponiveis += 1

        else:
            alugados += 1

        valortotal += veiculo['ValorDiaria']

    print(f' - Total de veículos: {total}')
    print(f' - Veículos disponíveis: {disponiveis}')
    print(f' - Veículos alugados: {alugados}')
    print(f' - Valor diário potencial: R$ {valortotal}')



def lerdados(veiculos):
    arquivo = open('dados.txt', 'r')
    cont = 1
    linhas = arquivo.readlines()
    teste = False

    for linha in linhas:

        if teste == False:
            cont = int(linha)
            teste = True
            continue

        termo =  linha.split(';')
        veiculo = {}
        
        veiculo['Id'] = int(termo[0])
        veiculo['Marca'] = termo[1]
        veiculo['Modelo'] = termo[2]
        veiculo['Ano'] = int(termo[3])
        veiculo['Placa'] = termo[4]
        veiculo['Cor'] = termo [5]
        veiculo['ValorDiaria'] = float(termo[6])
        veiculo['Disponivel'] = termo[7] == 'True'
        veiculos.append(veiculo)
    
    arquivo.close()
    return cont


def salvardados(veiculos, cont):
    
    arquivo = open('dados.txt', 'w')
    arquivo.write(f'{cont}\n')
    
    for veiculo in veiculos:
        
        arquivo.write(f'{veiculo['Id']};')
        arquivo.write(f'{veiculo['Marca']};')
        arquivo.write(f'{veiculo['Modelo']};')
        arquivo.write(f'{veiculo['Ano']};')
        arquivo.write(f'{veiculo['Placa']};')
        arquivo.write(f'{veiculo['Cor']};')
        arquivo.write(f'{veiculo['ValorDiaria']};')
        arquivo.write(f'{veiculo['Disponivel']};\n')
    
    arquivo.close()