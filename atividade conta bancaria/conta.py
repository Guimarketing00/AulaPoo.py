class Conta:
    def __init__(self,agencia,tipo_da_conta,numero_conta,saldo,pessoa):
        self.agencia= agencia
        self.tipo_da_conta=tipo_da_conta
        self.numero_conta=numero_conta
        self.saldo=saldo
        self.pessoa=pessoa
    
    def exibir_saldo(self):
        print(f'seu saldo é:{self.saldo}')       
    
    def exibir_dados_da_conta(self):
        print(f'sua agencia é:{self.agencia}')
        print(f'tipo da sua conta: {self.tipo_da_conta}')
        print(f'numero da sua conta: {self.numero_conta}')
        
    def exibir_dados_pessoais(self):
         self.pessoa.exibir_dados_pessoais()
    
