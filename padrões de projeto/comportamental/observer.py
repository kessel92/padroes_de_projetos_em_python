#define a dependência de um para muitos, quando um objeto muda, todos os dependentes são notificados.

class EventoClicar: # classe que define quem seŕa o centro das atenções. guarda a lista dos interessados e avisa a todos quando algo acontece. 
    
    def __init__(self):
        self._ouvintes = [] #cria uma lista vazia de pessoas ou objetos que seram avisados. o underscore (_) indica que essa lista é de uso interno da classe
        
    def assinar (self, fn): #esse método permite que alguém se inscreva para receber notificações. e fn é uma função que você passa como argumento.
        self._ouvintes.append(fn)
    
    def disparar(self, dados): # esse é o gatilho quando o evento acontece esse método, é chamado.
        for fn in self._ouvintes:
            fn(dados) # para cada função fn python executa passando os dados(a mensagem como argumento). É aqui que o aviso é dado de fato.
            
evento = EventoClicar() #cria uma insancia do evento
evento.assinar(lambda d: print(f'Ouvinte 1: {d} ')) # lambda d cria uma função anonima na hora
evento.assinar(lambda d: print (f'Ouvinte 2:`{d}'))
evento.disparar('Botão clicado!') # pega a frase botão clicado e a envia para todos as funções que assinamos antes.
        