# Desafio 01: Mensagem de boas-vindas
# Captura o nome do usuário como texto (string)
nome = input('Qual seu nome?')

# Exibe a saudação juntando os textos fixos com a variável informada
print('Olá', nome, 'Prazer em te conhecer!')


nome = input ('Qual seu nome ?')
print ('Olá', nome , 'Prazer em te conhecer')



# Desafio 02: Leitura e formatação de data
# Crie um script Python que leia o dia, o mês e o ano de nascimento
# de uma pessoa e mostre uma mensagem com a data formatada.
# codigo feito por mim
dia = input('Qual dia de nascimento ?')
mês = input('Qual mês de nascimento ?')
ano = input('Qual ano de nascimento ?')
print(dia + ' de ' + mês + ano)

# codigo correto 
dia = input('Qual dia de nascimento? ')
mes = input('Qual mês de nascimento? ')
ano = input('Qual ano de nascimento? ')
print('Você nasceu no dia', dia, 'de', mes, 'de', ano, '. Correto?')

# Relatório de Comparação

# 1. Variável com acento (mês -> mes):
# O Python aceita 'mês', mas a boa prática é usar 'mes' sem acento para evitar incompatibilidades.

# 2. Concatenação (+ vs vírgula ,):
# O uso de '+' cola os textos exatamente onde terminam. A vírgula dentro do print() insere os espaços automaticamente.

# 3. Falta do segundo conector ' de ':
# No código original ('dia + " de " + mês + ano'), o mês ficava grudado com o ano (ex: Janeiro2026).

# 4. Mensagem completa do desafio:
# Foi adicionado o texto contextual "Você nasceu no dia ... . Correto?" para formatar a mensagem conforme solicitado no exercício.

num1 =  int (input ( 'num1' ))
num2 = int (input ( 'num2' ))
print ( num1 + num2 )





