#fornece uma interface simplificada para um sistema complexo

class CPU:
    def iniciar(self):
        print('CPU iniciada')
        
class Memoria:
    def carregar(self):
        print('memória carregada')
        
class Disco:
    def ler(self):
        print('Disco lido')

class Computador: #Facade
    
    def __init__(self):
        
        self.cpu = CPU()
        self.mem = Memoria()
        self.disco = Disco()
        
    def ligar (self):
        self.cpu.iniciar()
        self.mem.carregar()
        self.disco.ler()
        print('computador iniciado')

Computador().ligar() 
