from collections import deque

def menu():
    print("\n🍔 Sanduba FATEC 1.0. É, uma hamburgueria na FATEC.")
    print("1 - Adicionar ingrediente ao lanche")
    print("2 - Remover último ingrediente")
    print("3 - Mostrar hambúrguer")
    print("4 - Finalizar hambúrguer")
    print("5 - Sair")

def main():
    pilha = deque()
    
    while True:
        menu()
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            ingrediente = input("Digite o ingrediente a ser adicionado: ").strip()
            if ingrediente:
                pilha.append(ingrediente)
                print(f"{ingrediente} foi adicionado(a) ao lanche.")

        elif opcao == "2":
            if pilha:
                removido = pilha.pop()
                print(f"{removido} foi removido do lanche.")
            else:
                print("Não tem ingredientes no seu lanche! Comece a cozinhar.")

        elif opcao == "3":
            if pilha:
                print("\nIngredientes no lanche:")
                for i, ingrediente in enumerate(pilha, start=1):
                    print(f"{i}. {ingrediente}")
            else:
                print("Não tem ingredientes no seu lanche! Comece a cozinhar.")

        elif opcao == "4":
          if pilha:
            pilha.clear()
            print("Lanche montado. Bom apetite!")
          else:
              print("Não tem ingredientes no seu lanche! Comece a cozinhar.")

        elif opcao == "5":
            print("Fechando o Sanduba FATEC 1.0. Até a próxima refeição!")
            break

        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main()