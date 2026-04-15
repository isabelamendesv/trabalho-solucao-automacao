
pecas_reprovadas = []
caixas = [[]]

# Armazena apenas um motivo de reprovação para cada peça, caso haja mais de um motivo, apenas o primeiro será registrado.
def avaliarPeca(id_peca, peso_peca, cor_peca, comprimento_peca):
    if peso_peca < 95 or peso_peca > 105:
        pecas_reprovadas.append({'id': id_peca, 'peso': peso_peca, 'cor': cor_peca, 'comprimento': comprimento_peca, 'motivo': 'O peso da peça não está entre 95 e 105 gramas.'})
        return False
    if cor_peca.lower() != 'azul' and cor_peca.lower() != 'verde':
        pecas_reprovadas.append({'id': id_peca, 'peso': peso_peca, 'cor': cor_peca, 'comprimento': comprimento_peca, 'motivo': 'A cor da peça não é azul ou verde.'})
        return False
    if comprimento_peca < 10 or comprimento_peca > 20:
        pecas_reprovadas.append({'id': id_peca, 'peso': peso_peca, 'cor': cor_peca, 'comprimento': comprimento_peca, 'motivo': 'O comprimento da peça não está entre 10 e 20 centímetros.'})
        return False
    return True

def checarId(id_peca):
    for caixa in caixas:
        for peca in caixa:
            if peca['id'] == id_peca:
                return True

    for peca in pecas_reprovadas:
        if peca['id'] == id_peca:
            return True 
    return False

def adicionarPecaAprovada(id_peca, peso_peca, cor_peca, comprimento_peca):
    peca = {'id': id_peca, 'peso': peso_peca, 'cor': cor_peca, 'comprimento': comprimento_peca}
    
    if len(caixas[-1]) < 10:
        caixas[-1].append(peca)
    else:
        caixas.append([peca])

def cadastrarNovaPeca():
    print('\n---------- CADASTRO DE NOVA PEÇA ----------')
    
    while True:
        try:
            id_peca = int(input('Id da peça: '))

            if checarId(id_peca):
                print(f'Erro: O ID {id_peca} já foi utilizado. Por favor, escolha um ID diferente.')
                continue
            
            peso_peca = int(input('Peso da peça (em gramas): '))
            cor_peca = input('Cor da peça: ')
            comprimento_peca = int(input('Comprimento da peça (em centímetros): '))

            if avaliarPeca(id_peca, peso_peca, cor_peca, comprimento_peca):
                adicionarPecaAprovada(id_peca, peso_peca, cor_peca, comprimento_peca)
                print('Aprovada e armazenada!')
            else:
                print('Reprovada e armazenada.')
            
            cadastrar_outra = int(input('\nPara cadastrar outra peça digite 1 e para retornar ao menu digite 0: '))
            if cadastrar_outra == 0:
                return
                
        except ValueError:
            print('Erro: Digite valores numéricos válidos para peso e comprimento.')

def removerPeca():
    id_peca = int(input('Id da peça a ser removida: '))

    for caixa in caixas:
        for peca in caixa:
            if peca['id'] == id_peca:
                caixa.remove(peca)
                print(f'\nPeça removida da caixa com sucesso.')
                return

    for peca in pecas_reprovadas:
        if peca['id'] == id_peca:
            pecas_reprovadas.remove(peca)
            print(f'\nPeça removida da lista de reprovadas com sucesso.')
            return

    print(f'Peça com ID {id_peca} não encontrada.')

def listarPecasAprovadas():
    total_aprovadas = sum(len(caixa) for caixa in caixas)
    
    if total_aprovadas == 0:
        print('\nNenhuma peça aprovada cadastrada.')
        return
    
    print('\n---------- PEÇAS APROVADAS ----------')
    print(f'\nTotal de peças aprovadas: {total_aprovadas}')

    for n_caixa, caixa in enumerate(caixas, 1):
        if caixa:
            print(f'\nCaixa {n_caixa}:')
            for peca in caixa:
                print(f"   ID: {peca['id']}, Peso: {peca['peso']}g, Cor: {peca['cor']}, Comprimento: {peca['comprimento']}cm")
    
    print('---------- FIM DA LISTA DE APROVADAS ----------')

def listarPecasReprovadas():
    if len(pecas_reprovadas) == 0:
        print('\nNenhuma peça reprovada cadastrada.')
        return
    
    print('\n---------- PEÇAS REPROVADAS ----------')
    
    for peca in pecas_reprovadas:
        print(f"   ID: {peca['id']}, Peso: {peca['peso']}g, Cor: {peca['cor']}, Comprimento: {peca['comprimento']}cm, Motivo de reprovação: {peca['motivo']}")
    
    print(f'\nTotal de peças reprovadas: {len(pecas_reprovadas)}')
    print('---------- FIM DA LISTA DE REPROVADAS ----------')

def relatorioConsolidado():
    total_aprovadas = sum(len(caixa) for caixa in caixas)
    total_reprovadas = len(pecas_reprovadas)
    
    print('\n---------- RELATÓRIO CONSOLIDADO ----------')
    
    print(f'\nTotal de peças aprovadas: {total_aprovadas}')
    print(f'Total de peças reprovadas: {total_reprovadas}')
    
    total_caixas = len(caixas) if total_aprovadas > 0 else 0
    print(f'Quantidade de caixas utilizadas: {total_caixas}')
    print('\n---------- FIM DO RELATÓRIO CONSOLIDADO ----------')

def gerarRelatorios():
    """Menu de relatórios com opções de listagem"""
    while True:
        print('\n---------- RELATÓRIOS DISPONÍVEIS ----------')
        print('1 - Listar peças aprovadas')
        print('2 - Listar peças reprovadas')
        print('3 - Relatório consolidado')
        print('4 - Voltar ao menu anterior')
        
        opcao = input('\nEscolha uma opção: ')
        
        if opcao == '1':
            listarPecasAprovadas()
        elif opcao == '2':
            listarPecasReprovadas()
        elif opcao == '3':
            relatorioConsolidado()
        elif opcao == '4':
            return
        else:
            print('Opção inválida. Tente novamente.')

def mostrarMenu():
    while True:
        print('\n---------- MENU DE CONTROLE DE PEÇAS FABRICADAS ----------')
        print('1 - Cadastrar nova peça')
        print('2 - Remover peça cadastrada')
        print('3 - Gerar relatórios')
        print('4 - Sair')
        
        acao = input('\nEscolha uma opção: ')
        
        if acao == '1':
            cadastrarNovaPeca()
        elif acao == '2':
            removerPeca()
        elif acao == '3':
            gerarRelatorios()
        elif acao == '4':
            print('Saindo do programa...')
            break
        else:
            print('Opção inválida. Tente novamente.')

# Programa principal
if __name__ == '__main__':
    mostrarMenu()
