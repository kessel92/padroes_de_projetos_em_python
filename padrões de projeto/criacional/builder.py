#separa a construção de um objeto complexo de sua representação

class Pizza:
    
    def __init__(self):
        
        self.massa = None
        self.molho = None
        self.recheio = None
    
    def __str__(self): #Todo método __str__ precisa retornar uma string
                       #str é um método mágico porque tem dois underlines, ele tem a função de decidir o que aparece na tela quando se á um print() no seu objeto,
                       # sem ele seria impresso <__main__.Pizza object at 0x7f8a1c2b34> (que é apenas o endereço de memória dele).{self.massa}: O Python olha
                       #dentro do objeto (self), busca o que está guardado na gaveta massa e coloca ali no meio da frase.
                       #o __str__ é um método que o Python chama automaticamente sempre que você tenta transformar um objeto em uma string (texto).
                       #Isso acontece principalmente em dois momentos: Quando você usa print(objeto) Quando você usa str(objeto).

        return (f'Pizza: {self.massa}, {self.molho}, {self.recheio}')

class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()
    def com_massa(self, massa):
        self.pizza.massa = massa
        return self
    def com_molho(self, molho):
        self.pizza.molho
        return self
    def com_recheio(self, recheio):
        self.pizza.recheio = recheio
        return self
    def build(self):
        return self.pizza
pizza = (PizzaBuilder().com_massa('fina').com_molho('tomate').com_recheio('queijo').build())

print (pizza)
               
        
#O self (que significa "si mesmo") é a forma de o objeto dizer "isso me pertence".

#Quando você escreve self.massa = massa, você está dizendo: "Pegue o valor que recebi e guarde na MINHA gaveta chamada massa".
# Sem o self, o Python acharia que massa é apenas uma variável temporária que deve ser jogada fora assim que a função terminar.
#No Python, o self não é automático como o this em Java ou C++.
#O Python exige que você o declare explicitamente como o primeiro parâmetro de qualquer função dentro de uma classe para que
#ele saiba que aquela função deve agir sobre os dados daquele objeto específico, e não sobre a classe inteira.