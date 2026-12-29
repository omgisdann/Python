from financepy import *


#USUARIO
Teste_Usuario3 = Usuario("jonathan", "jonathan@gmail.com")



#MOVIMENTACAO
Teste_Movimentacao = Movimentacoes(Teste_Usuario3)
Teste_Movimentacao.criando_receita(9000, 'Salário')



#VISUALIZAR
Teste_Visualizacao = Visualizar_Movimentacoes()
Teste_Visualizacao.visualizar()