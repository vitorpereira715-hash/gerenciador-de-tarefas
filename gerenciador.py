# ==========================
# GERENCIADOR DE TAREFAS
# Autor: Vitor
# ==========================
# Projeto simples em Python (terminal)
# Funções: adicionar, listar, concluir e remover tarefas
# Estruturas usadas: lista, dicionário, funções, loops

# ==========================
# LISTA PRINCIPAL
# ==========================
# Aqui ficam todas as tarefas do sistema
# Cada tarefa é um dicionário com nome e status

tarefas = []

def adicionar_tarefa():
    tarefa = input("Digite a nova tarefa: ")
    tarefas.append({"nome": tarefa, "concluida": False})
    print("Tarefa adicionada!\n")

# ==========================  ^
# ADICIONAR TAREFA            |
# ==========================
# input() → pega o que o usuário digita
# append() → adiciona na lista

def listar_tarefas():
    print("\n=== LISTA DE TAREFAS ===")

    if not tarefas:
        print("Nenhuma tarefa cadastrada.\n")
        return

    for i, t in enumerate(tarefas):
        status = "✔" if t["concluida"] else "✖"
        print(f"{i + 1} - {t['nome']} [{status}]")

    print()

# ==========================  ^
# LISTAR TAREFAS              |
# ==========================  
# enumerate() → pega posição + valor
# if not tarefas → verifica lista vazia
# operador ternário → ✔ ou ✖



def concluir_tarefa():
    listar_tarefas()

    try:
        num = int(input("Número da tarefa concluída: ")) - 1
        if 0 <= num < len(tarefas):
            tarefas[num]["concluida"] = True
            print("Tarefa marcada como concluída!\n")
        else:
            print("Número inválido!\n")
    except:
        print("Entrada inválida!\n")

# ==========================
# REMOVER TAREFA              |
# ==========================  v
# pop() → remove item da lista pelo índice

def remover_tarefa():
    listar_tarefas()

    try:
        num = int(input("Número da tarefa para remover: ")) - 1
        if 0 <= num < len(tarefas):
            tarefas.pop(num)
            print("Tarefa removida!\n")
        else:
            print("Número inválido!\n")
    except:
        print("Entrada inválida!\n")

# ==========================
# MENU PRINCIPAL
# ==========================
# while True → loop infinito (menu sempre volta)
# if/elif → controla opções
# break → sai do programa

def menu():
    while True:
        print("=== GERENCIADOR DE TAREFAS ===")
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Concluir tarefa")
        print("4 - Remover tarefa")
        print("5 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_tarefa()
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            concluir_tarefa()
        elif opcao == "4":
            remover_tarefa()
        elif opcao == "5":
            print("Saindo...")
            break
        else:
            print("Opção inválida!\n")


menu()