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

