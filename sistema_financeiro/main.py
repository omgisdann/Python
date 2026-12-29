from financepy import *


#USUARIO
#Teste_Usuario2 = Usuario("Roger", "Rogerio@gmail.com")



#MOVIMENTACAO
#Teste_Movimentacao = Movimentacoes("Rogerio", Teste_Usuario2)



#MODIFICACAO
Teste_Modificacao = Modificacao('Editar', 3)
dado = Teste_Modificacao.editar_movimentacao('despesa', 'destino', None, None, None, 'compras de móveis que eram totalmente necessários')
print(dado)

#VISUALIZAR
Teste_Visualizacao = Visualizar_Movimentacoes()
Teste_Visualizacao.visualizar()