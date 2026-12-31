from financepy import *

#CRIACAO USUARIO
teste_usuario = Usuario('Danilo', 'Daniloteste@gmail.com', '12345')


#AUTENTICACAO
teste_autenticacao = Autenticacao('12345')
dado = teste_autenticacao.validar_autenticacao(teste_usuario)
print(dado)
