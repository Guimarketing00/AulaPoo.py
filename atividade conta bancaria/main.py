from conta import Conta
from pessoa import Pessoa

pessoa= Pessoa('Guilherme Batista Alves','12713976766','guilhermebatista93560@gmail.com','21979633608')
conta= Conta('santander','corrente','02112790966','10.000,00', pessoa)

conta.exibir_dados_pessoais()
conta.exibir_dados_da_conta()
conta.exibir_saldo()