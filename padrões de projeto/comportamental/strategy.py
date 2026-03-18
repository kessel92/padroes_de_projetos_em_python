from typing import Callable #importa um tipo especial para indicar que uma variável pode ser uma função.

def ordenar_crescente (dados):            # |
    return sorted (dados)                 # |-> Aqui definimos duas funções independentes elas são nossas estratégias
def ordenar_decrescente(dados):           # |
    return sorted (dados, reverse=True)   # |

class Sorteador: # define a classe que usará a estratégia 
    
    def __init__(self, estrategia: Callable): #Quando criamos o Sorteador, passamos para ele qual função ele deve usar.
                                              #O self.estrategia guarda essa função dentro do objeto.
                                              #Note que o self aqui serve para o objeto lembrar qual "chip" de ordenação ele recebeu.
        self.estrategia = estrategia
    
    def ordenar (self, dados): #esse método não sabe ordenar sozinho. Ele simplemente pega os dados e os entrega para a função que foi guardada em self.estratégia
        return self.estrategia(dados)
    
s = Sorteador(ordenar_decrescente) #aqui criamos o objeto s. Ao passarmos ordenar_decrescente(sem os parênteses), estamos entregando a lógica de decrescente para o objeto. 

print(s.ordenar([3,1,4,1,5])) #chamamos o método ordenar. o objeto s olha para dentro de si. e vê que sua estratégia atual é decerescente, aplica na lista
                              # e devolve o resultado.
#[5, 4, 3, 1, 1]
        