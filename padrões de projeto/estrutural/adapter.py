#converte a interface de uma classe em outra que o cliente espera.

class SistemaAntigo:
    
    def operacao_antiga(self):        
        return 'dados do sistema antigo'
    
class Adapter:
    
    def __init__(self, sistema):
        self.sistema = sistema
    
    def operacao_nova(self):
        return self.sistema.operacao_antiga().upper()

adapter = Adapter(SistemaAntigo())
print(adapter.operacao_nova()) #DADOS DO SISTEMA ANTIGO

# 1. Criamos o sistema antigo
#antigo = SistemaAntigo()

# 2. Colocamos o "adaptador" em volta dele
#adapter = Adapter(antigo)

# 3. Agora chamamos o método novo, que por baixo dos panos usa o antigo
#print(adapter.operacao_nova())  # Saída: DADOS DO SISTEMA ANTIGO
                                                                    
#Por que esse padrão é útil para você?
#Imagine que você está trabalhando na SPP e o Exército decide atualizar um sistema de banco de dados:

#O Sistema Antigo (Legado): Retorna os nomes dos militares em letras minúsculas.

#O Sistema Novo: Seu código novo de Data Science exige que todos os nomes estejam em letras maiúsculas para cruzar com o banco do MySQL.

#O Problema: Você não pode mexer no código do "Sistema Antigo" (talvez você nem tenha acesso a ele).

#A Solução é o seu Adapter: Você cria essa classe "ponte". Ela recebe o objeto do sistema antigo, chama a função original,
#trata os dados e entrega do jeitinho que o seu novo código precisa