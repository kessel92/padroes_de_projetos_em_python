from functools import wraps

#adiciona resposabilidades a um objeto dinamicamente
def log(func): # recebe um argumento que é a função que ele ira embrulhar nesse caso a função somar def somar
    @wraps(func) #embrulho da func, garante que somar.__name__ continue sendo 'somar'
    def wrapper(*args, **kwargs): # aqui criamos a funcao que vai ficar em volta da original,
                                  # *args captura todos os números passados('como 2 e 3'), **kwargs captura argumentos com nome(ex: valor = 10).
                                  # esse dois garntem que decorator funcione com qualque funcao
        print(f'Chamando {func.__name__}...')# execução do log, avisa no terminal qual funcao esta sendo disparada.(1ª tarefa extra)
        resultado = func(*args,**kwargs)
        print('Concluído!') #executa a (2ª tarefa extra)
        return resultado # o resultado da função orginal
    return wrapper #O decorator log termina devolvendo a função "embrulhada
    
# decorator log devolve a função embrulhada agora sempre que você usar somar python usará o wrapper no seu lugar. @log diz ao python antes de carregar a função
     # passe ela pelo processo log
@log 
def somar(a, b):
    return a + b


resultado_final = somar(2,3)
print(f'Resultado da soma: {resultado_final}')

#Resumo Visual

#Imagine o processo como uma Loja de Presentes:
#Segundo return (return wrapper): É o dono da loja te entregando a caixa fechada.
#Ele está dizendo: "Tome aqui o serviço de embrulho". Isso acontece uma vez só, quando o script carrega.
#Primeiro return (return resultado): É o que acontece quando você abre a caixa. Você encontra o presente
#(o resultado da soma) lá dentro. Isso acontece toda vez que você usa a função.

#O que acontece se você errar os returns?

#Esquecer o return resultado: A função roda, faz o log, mas você nunca recebe o valor de volta (seu resultado_final fica vazio/None).
#Esquecer o return wrapper: O Python vai dar erro logo no início, dizendo que o decorator não retornou uma função válida para substituir a original.
#Ficou mais claro por que um entrega a "ferramenta" e o outro entrega o "valor"? Se quiser, posso te mostrar o que acontece com o código se a gente remover um deles!