from financepy import *


#USUARIO
#Teste_Usuario3 = Usuario("Alex", "alex@gmail.com")



'''#MOVIMENTACAO
Teste_Movimentacao = Movimentacoes("Despesa", Teste_Usuario1)
Teste_Movimentacao = Movimentacoes("Receita", Teste_Usuario2)
'''


#MODIFICACAO
Teste_Modificacao = Modificacao('Excluir', 1)
dado = Teste_Modificacao.excluir_movimentacao()


#VISUALIZAR
Teste_Visualizacao = Visualizar_Movimentacoes()
Teste_Visualizacao.visualizar()