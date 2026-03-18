# singleton
#garante que uma classe tenha apenas um instancia

class Singleton:
    _instancia = None # é um atributo de classe que começa vazio e que guardará a unica cópia permitida do objeto underline (_) é uma convenção para dizer que a variável é de uso interno da classe
    
    def __new__(cls): # __init__ (configura o objeto já criado), __new__(é o verdadeiro nascimeto do objeto), é o verdadeiro construtor de um objeto em python.
                      # o parâmetro cls representa a propria classe do singleton
        if cls._instancia is None: # jé existe alguém dentro do nosso bau?
            cls._instancia = super().__new__(cls) # se o bau estiver vazio chama o criador de objetos para fabricar a primeira e única instancia e guardala em instancia
                                                #super() é uma função especial que serve para chamar o "pai" de uma classe.
                                                # O ponto em Python é o operador de acesso. Ele indica que o que vem depois pertence ao que veio antes
                                                #Na linha: super().__new__(cls)

                                                # super(): Chama a classe pai (a classe object).

                                                # .: Diz "acesse o método que eu vou descrever agora".

                                                # __new__: É o método da classe pai que queremos usar.
                                                # Sua classe Singleton "sequestrou" o comando de criação.
                                                #Mas ela mesma não sabe como falar com o processador para reservar memória.
                                                #Então, ela usa o super().__new__(cls) para pedir para a classe pai original:
                                                #"Por favor, fabrique um objeto real para mim agora, mas use as minhas configurações (cls)
                                                                                                
        return cls._instancia # o método entrega o que extá no báu, se acabou de ser criado entrega a nova, se já estva criado enrega a antiga instância

s1 = s1 = Singleton() #python chama __new__ . como o bau estava None, ele cria o objetoe coloca em s1.
s2 = s2 = Singleton() #python chama __new__ novamente. mas agora o báu não estava vazio, ele somplesmente pega o objeto que já estava em lá e entrega para s2.

print (s1 is s2) # o operador is não olha o valor, somente o endereçõ de memoria

#porque é últil: garante que conexões com bancos de dados ou seções de usuarios seja abertas somente um vez
