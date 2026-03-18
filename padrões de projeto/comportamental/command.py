# encapsula uma requisição como objeto
#isso permite que voce trate ordens com pácotes que podem ser colocados em listas, enfileirados ou agendados,

class Luz: # essas é a classe receptora que sabe realmente realizar o trabalho,
           #ela não sabe nada sobre os objetos de comando, ela aṕenas executas a funções quando chamda
    
    def ligar(self):
        print('luz ligada')
        
    def desligar(self):
        print('luz desligada')
        
class ComandoLigar: # aqui é aonde acontece a mágica em vez de chamar luz.ligar() diretamente,criamos uma classe para representar essa ordem.
    
    def __init__(self,luz): #esse objeto recebe luz e o guarda. É como se o objeto recebesse o endereço de quem ele deve operar.
        self.luz = luz
    def executar(self):     #quem chama executar não precisar saber o que tem dentro do comando.
        self.luz.ligar()
        
class ComandoDesligar:
    
    def __init__(self, luz):
        self.luz = luz
    
    def executar(self):
        self.luz.desligar()

luz = Luz() #criamos o objeto que será controlado

comandos = [ComandoLigar(luz), ComandoDesligar(luz)] #aqui está o poder do padrao, criamos uma lista de objetos, note que cada item da lista é uma 'ordem'
                                                     #pronta para ser disparada.
 
for cmd in comandos: #aqui percorremos a lista de comandos
    cmd.executar() # Para o python, não importa se o comando é de ligar ou desligar. Ele apenas chama .executar(). O objeto sabe o que fazer sozinho.
    
#Você coloca todos os as rotinas ou objetos ou scripts em uma lista de execução. 
    

        
        