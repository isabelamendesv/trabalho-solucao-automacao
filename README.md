# Controle de Peças

Este programa em Python controla o cadastro, avaliação e relatório de peças fabricadas.

## Funcionamento

### Menu principal

O programa exibe um menu principal onde você pode:

1. Cadastrar nova peça
2. Remover peça cadastrada
3. Gerar relatórios
4. Sair

Ao cadastrar uma nova peça, o sistema pede:

- ID da peça
- Peso em gramas
- Cor da peça
- Comprimento em centímetros

A peça é avaliada com as regras:

- peso deve estar entre 95 e 105 gramas
- cor deve ser `azul` ou `verde`
- comprimento deve estar entre 10 e 20 centímetros

Se a peça for aprovada, ela é armazenada em uma lista de caixas. Cada caixa armazena no máximo 10 peças. Quando a caixa atual fica cheia, o programa cria uma nova caixa.

Se a peça for reprovada, ela é registrada em uma lista de reprovadas com o motivo da reprovação.

É possível remover o cadastro de uma peça digitando o id da peça.

### Menu de relatórios

1. Listar peças aprovadas
2. Listar peças reprovadas
3. Relatório consolidado
4. Voltar ao menu anterior

## Como rodar o programa

É possível rodar programas python online em diversos sites (online-python.com, programiz.com, etc).

### Requisitos

Caso queira rodar localmente na sua máquina é necessário o dowload e instalação (python.org).
- Python 3 instalado

### Passo a passo

1. Abra o terminal no diretório do projeto:
   ```bash
   cd "g:\My Drive\Unifecaf - IA e Automação Digital\Algoritmo\trabalho-solucao-automacao"
   ```
2. Execute o programa:
   ```bash
   python index.py
   ```
3. Siga as instruções do menu exibido no terminal.

OBS: No Visual Studio Code é possível rodar no terminar integrado.

## Exemplos de entrada e saída

### Exemplo 1: cadastrar peça aprovada

Entrada:
```
1
101
azul
15
0
3
```
Saída esperada:
```
---------- CADASTRO DE NOVA PEÇA ----------
Id da peça: 1
Peso da peça (em gramas): 101
Cor da peça: azul
Comprimento da peça (em centímetros): 15
Aprovada e armazenada!

Para cadastrar outra peça digite 1 e para retornar ao menu digite 0: 0
```

### Exemplo 2: cadastrar peça reprovada

Entrada:
```
1
2
90
verde
12
0
3
```
Saída esperada:
```
---------- CADASTRO DE NOVA PEÇA ----------
Id da peça: 2
Peso da peça (em gramas): 90
Cor da peça: verde
Comprimento da peça (em centímetros): 12
Reprovada e armazenada!

Para cadastrar outra peça digite 1 e para retornar ao menu digite 0: 0
```

### Exemplo 3: gerar relatório consolidado

Entrada:
```
3
3
4
```
Saída esperada:
```
---------- RELATÓRIOS DISPONÍVEIS ----------
1 - Listar peças aprovadas
2 - Listar peças reprovadas
3 - Relatório consolidado
4 - Voltar ao menu anterior

Escolha uma opção: 3

---------- RELATÓRIO CONSOLIDADO ----------

Total de peças aprovadas: 1
Total de peças reprovadas: 1
Quantidade de caixas utilizadas: 1

---------- FIM DO RELATÓRIO CONSOLIDADO ----------
```

> Observação: os exemplos acima assumem que você já cadastrou uma peça aprovada e uma peça reprovada antes de escolher a opção de relatório.
