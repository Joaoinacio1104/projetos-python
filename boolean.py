# EXERCÍCIO 1 - Booleano básico
estudando = True
print(estudando)


# EXERCÍCIO 2 - Maioridade
idade = 19
maior_de_idade = idade >= 18

print('Idade:', idade)
print('Maior de idade?', maior_de_idade)


# EXERCÍCIO 3 - Nota
nota = 7
aprovado = nota >= 6

print('Nota:', nota)
print('Aprovado?', aprovado)


# EXERCÍCIO 4 - Temperatura
temperatura = 32
esta_quente = temperatura >= 30

print('Temperatura:', temperatura)
print('Está quente?', esta_quente)


# EXERCÍCIO 5 - IF e ELSE
temperatura = 32
esta_quente = temperatura >= 30

if esta_quente:
    print('Está quente')
else:
    print('Não está quente')


# EXERCÍCIO 6 - Dinheiro
dinheiro = 800
preco = 650
pode_comprar = dinheiro >= preco

print('Dinheiro:', dinheiro)
print('Preço:', preco)
print('Pode comprar?', pode_comprar)


# EXERCÍCIO 7 - Estoque
estoque = 15
pedido = 20
tem_estoque = estoque >= pedido

print('Estoque:', estoque)
print('Pedido:', pedido)
print('Tem estoque suficiente?', tem_estoque)

senha_cadastrada = 1234
senha_digitada = 4321
senha_correta = senha_digitada == senha_cadastrada
print ('Senha digitada' , senha_digitada)
print ('Senha correta' , senha_correta)
print (senha_correta)

capacidade_maxima = 80 
capacidade_atual = 25
capacidade_desejada = 60 
capacidade_disponivel = capacidade_maxima - capacidade_atual
pode_abastecer = capacidade_disponivel >= capacidade_desejada
print ('Capavidade Maxima' , capacidade_maxima)
print ('Capacidade Atual' , capacidade_atual)
print ('Capacidade Desejada' , capacidade_desejada)
print ('Pode abastecer' , pode_abastecer)

salario = 2500
despesas = 1800
preco_celular =  800 
dinheiro_restante = salario - despesas
pode_comprar = dinheiro_restante >= preco_celular
print ('Salario e' , salario)
print ('Despesas' , despesas)
print ('Preco do celular' , preco_celular)
print ('Pode comprar' , pode_comprar)


estoque = 15 
unidades_solicitadas = 8 
pode_comprar = estoque >= unidades_solicitadas 
if estoque >= unidades_solicitadas :
    print ('Compra autorizada')
else :
    print ('Estoque insuficiente')
    
    
    
    
saldo = 1500
valor_notebook = 1200
if saldo >= valor_notebook :
    print ('Pode comprar')
else :
    print ('Nao pode comprar')
    
    
saldo = 1500
saque = 800
if saque > saldo :
    print ('Saldo insuficiente')
elif saque == saldo :
    print ('Conta zerada')
else :
    print ('Realizar saque' , saldo)

nota_1 = 8
nota_2 = 5
media = (nota_1 + nota_2) / 2 
if media >= 7 :
    print ('Aprovado')
elif media >= 5 < 7 :
    print ('Recuperaçao')
else :
    ('Reprovado')
    
    
    

    
    


    
 
 
 
 
 
 