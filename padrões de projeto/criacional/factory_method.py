#define uma interface para criar objetos, mas delega às subclasses a decisão de qual classe instanciar. Promove o príncipio Open/Closed.
#quando usar:
#1)quando não se sabe antecipadamente o tipo exato de objeto que se deseja criar
#2)quando se deseja que as subclasses controlem a criação
#3)Para descoplar o código cliente das classes concretas

from abc import ABC, abstractmethod

class Animal(ABC):
    # abstract method força as classes a implementar 'falar'
    @abstractmethod
    def falar(self) -> str:
        pass
    
#produto concreto nº1 implementa o contrato de animal
class Cachorro (Animal):
    def falar(self) -> str:
        return 'Au Au!' #comportamento especifíco

#produto concreto nº2 outra implementação do mesmo contrato
class Gato (Animal):
    def falar(self) -> str:
        return 'Miau!'
    
def fabrica_animal(tipo: str) -> Animal:
    catalogo = {'cachorro': Cachorro, 'gato': Gato}
    #.get() retorna None se tipo não existe; ()instancia a classe
    cls = catalogo.get(tipo)
    if cls is None:
        raise ValueError(f'Tipo deseconhecido:{tipo}')
    return cls()# instancia de classe escolhida
    
# O cliente não sabe qual classe concret está usando
animal = fabrica_animal('cachorro')
print(animal.falar()) # Au Au!

#elimina o acoplamento entre o criador e o produto concreto
#facilita adicionar novos tipos sem alterar o código existente(open/closed)
# Código cliente trabalha com abstraçãoes, não implementações.