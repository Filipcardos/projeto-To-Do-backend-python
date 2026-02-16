tarefas = []

def mostrar_menu():
    return """
              1 - Adicionar tarefas
              2 - Listar tarefas
              3 - Concluir tarefas
              4 - Remover tarefas
              5 - Sair"""

def adicionar_tarefa(tarefas):
    descricao = input("Descrição: ")
    tarefa = { 'Descrição': descricao,
               'concluida': False}
    tarefas.append(tarefa)
    return tarefa

def listar_tarefas(tarefas):
    posicao = 0
    for tarefa in tarefas:
        posicao += 1
        print(f'\nAtividade Nº{posicao} - {tarefa}')

def concluir_tarefa(tarefas):
    listar_tarefas(tarefas)
    index = int(input('Número da tarefa concluida: '))
    index -= 1   
    tarefas[index]['concluida'] = True

def remover_tarefa(tarefas):
    listar_tarefas(tarefas)
    index = int(input("Tarefa que deseja remover: "))
    index -= 1   
    tarefas.pop(index)
    return 'Tarefa Removida!'


while True:
    print(mostrar_menu())
    opcao = int(input("\nVocê deseja: "))

    if opcao == 1:
        print(adicionar_tarefa(tarefas))
    elif opcao == 2:
        listar_tarefas(tarefas)  
    elif opcao == 3:
        concluir_tarefa(tarefas)  
    elif opcao == 4:
        print(remover_tarefa(tarefas))
    elif opcao == 5:
        print("Programa finalizado")
        break
    else:
        print("Opção invalida, tente novamente! ")
