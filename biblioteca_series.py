series = []


def cadastrar():
    titulo = input("Título: ")
    genero = input("Gênero: ")
    ano = int(input("Ano: "))
    nota = float(input("Nota (0 a 10): "))

    while nota < 0 or nota > 10:
        print("Nota inválida. Digite um valor entre 0 e 10.")
        nota = float(input("Nota (0 a 10): "))

    serie = {
        "titulo": titulo,
        "genero": genero,
        "ano": ano,
        "nota": nota
    }
    series.append(serie)
    print("Série cadastrada!\n")


def listar():
    if len(series) == 0:
        print("Nenhuma série cadastrada.\n")
        return

    print("\n--- Séries cadastradas ---")
    for i in range(len(series)):
        s = series[i]
        print(f"{i + 1}. {s['titulo']} | {s['genero']} | {s['ano']} | Nota: {s['nota']}")
    print()


def buscar():
    if len(series) == 0:
        print("Nenhuma série cadastrada.\n")
        return

    termo = input("Digite o título para buscar: ").lower()
    achou = False

    for s in series:
        if termo in s["titulo"].lower():
            print(f"- {s['titulo']} ({s['ano']}) | {s['genero']} | Nota: {s['nota']}")
            achou = True

    if not achou:
        print("Nenhuma série encontrada.")
    print()


def remover():
    if len(series) == 0:
        print("Nenhuma série cadastrada.\n")
        return

    listar()
    pos = int(input("Número da série para remover: ")) - 1

    if pos >= 0 and pos < len(series):
        removida = series.pop(pos)
        print(f"'{removida['titulo']}' foi removida.\n")
    else:
        print("Número inválido.\n")


while True:
    print("=== Biblioteca de Séries ===")
    print("1 - Cadastrar série")
    print("2 - Listar séries")
    print("3 - Buscar série")
    print("4 - Remover série")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        buscar()
    elif opcao == "4":
        remover()
    elif opcao == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida.\n")