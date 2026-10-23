print (13+17) 
# Saída: 30
print (10+5)
# Saída: 15
print ('1' + '1')
# Saída: 11   

nome = 'Joao'
idade = 19 
peso = 65.1
print (nome,idade,peso)

nome = input ('Qual seu nome ? ')
idade = input ('Qual é a sua idade ?')
peso = input ('Qual é o seu peso ?')
print (nome,idade,peso) 
 


# ==============================================================================
# MÓDULO: FUNDAMENTOS BÁSICOS DE PYTHON (Curso em Vídeo - Mundo 1)
# ==============================================================================

# ------------------------------------------------------------------------------
# 1. OPERAÇÕES MATEMÁTICAS vs. CONCATENAÇÃO DE TEXTO (STRINGS)
# ------------------------------------------------------------------------------
# Números sem aspas realizam operações aritméticas (soma matemática)
print(13 + 17)  # Saída: 30
print(10 + 5)   # Saída: 15

# Números entre aspas simples (' ') são tratados como texto (string).
# O operador '+' entre textos realiza concatenação (junção dos caracteres).
print('1' + '1')  # Saída: 11


# ------------------------------------------------------------------------------
# 2. DECLARAÇÃO E ATRIBUIÇÃO DE VARIÁVEIS (VALORES FIXOS)
# ------------------------------------------------------------------------------
# O sinal '=' é o operador de atribuição ( variável , recebe ).
nome = 'Joao'   # Tipo: string (str)
idade = 19      # Tipo: número inteiro (int)
peso = 65.1     # Tipo: ponto flutuante / decimal (float)

# Exibição de múltiplas variáveis separadas por vírgula (cria espaços automáticos)
print(nome, idade, peso)  # Saída: Joao 19 65.1


# ------------------------------------------------------------------------------
# 3. ENTRADA INTERATIVA DE DADOS COM input()
# ------------------------------------------------------------------------------
# A função input() pausa a execução, lê o texto digitado pelo usuário e armazena na variável.
# NOTA: Todo dado retornado pela função input() é SEMPRE do tipo string (str).
nome = input('Qual seu nome ? ')
idade = input('Qual é a sua idade ? ')
peso = input('Qual é o seu peso ? ')

# Exibe os dados capturados dinamicamente pelo terminal
print(nome, idade, peso)





nome = input('Qual seu nome ?')
cidade = input('Qual sua cidade ?')
curso = input ('Qual seu curso ? ')
print ('Qual seu nome {}'.format(nome))
print ('Qual sua cidade {}'.format (cidade))
print ('Qual seu curso {}'.format (curso))

nome = input(' Qual seu nome')
idade = int(input('Qual sua idade'))
nova_idade = idade + 5
print (' seu nome {}'.format(nome)) 
print (' sua idade {}'.format(idade)) 
print ('sua nova idade {}'.format(nova_idade))


nome = input('Qual seu nome ?')
idade = int(input('Qual sua idade ?'))
maior_de_idade = idade >= 18
print ('Qual seu nome {}'.format(nome))
print ('Qual sua idade {}'.format(idade))
print ('E maior de idade ? {}'.format(maior_de_idade))


dado = input('Digite o dado')
print(type(dado))
if dado.isnumeric():
    print ('Sim')
else :
    print ('Nao')


dado = input('Digite o dado')
print(type(dado))
print ('E numerico ? {} '.format(dado.isnumeric()))


nome =  input('Qual seu nome ?')
idade = input('Qual sua idade ?')
print(type(idade))
print ('E numerico ?{}'.format(idade.isnumeric()))
print ('Nome do jogaodor {}'.format(nome))
print ('idade do jogador {}'.format(idade))


produto = input('Nome do produto')
preco_unitario = int(input('Valor unitario'))
quantidade = int(input('Quantidade do produto'))
total = quantidade * preco_unitario
print ('Item {}'.format(produto))
print ('preco_unitario {}'.format(preco_unitario))
print ('Quantidade{}'.format(quantidade))
print ('Total da compra {}'.format(total))