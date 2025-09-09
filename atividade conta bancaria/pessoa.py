class Pessoa():
     def __init__(self,nome_completo,cpf,email,telefone):
         self.nome_completo=nome_completo
         self.cpf=cpf
         self.email=email
         self.telefone=telefone
     
     def exibir_dados_pessoais(self):
        print(f'seu nome completo é: {self.nome_completo}')
        print(f'seu cpf é:{self.cpf}')
        print(f'seu email é:{self.email}')
        print(f'seu telefone é: {self.telefone}')
        
     
    