Total_conta = float(input('O valor totaL e'))
Quantidade_pessoas = int(input('Quantidade de pessaos e'))
Valor_por_pessoa = Total_conta / Quantidade_pessoas
taxa_adicional = 10/100 * Total_conta
taxa_pessoa = taxa_adicional / Quantidade_pessoas
valor_final = Valor_por_pessoa + taxa_pessoa
print ('O valor por pessoa e {:.2f}'.format(Valor_por_pessoa))
print ('O valor final e {:.2f}'.format (valor_final))