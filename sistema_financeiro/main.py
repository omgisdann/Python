from financepy import *

#USUARIO
Teste_Usuario = Usuario('Danilo', 'DaniloTeste@Teste.com')




#MOVIMENTACAO
Teste_Movimentacao = Movimentacoes("Receita", Teste_Usuario)


#VISUALIZAR
Teste_Visualizacao = Visualizar_Movimentacoes()
Teste_Visualizacao.visualizar()