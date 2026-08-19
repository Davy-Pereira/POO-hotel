from Hotel import Hotel

hotel = Hotel()

def menu():
    while True:
        try:
            print("====  Menu   ====")
            print("1. se cadastrar")
            print("2. Cheking")
            print("3. Chekout")
            print("4. Clientes")
            print("5. Exit")
            client_op = int(input("Inserir: "))
            if client_op == 1:
                cadastro()
                break
            elif client_op == 2:
                cheking()
                break
            elif client_op == 3:
                chekout()
                break
            elif client_op == 4:
                hotel.show_clients()
                continue
            elif client_op == 5:
                break
            
        except ValueError:
            print("Insira apenas valores validos")
            continue



def cadastro():
    try:
        nome = input("Nome: ")
        doc = int(input("Documento: "))
        hotel.novo_cliente(nome, doc)
        menu()
    except ValueError:
        print("Insira um valor valido")


def cheking():
    try:
        nome = input("Nome: ")
        doc = int(input("Documento: "))
        hotel.cheking(nome, doc)
        menu()
    except ValueError:
        print("Insira um valor valido")


def chekout():
    try:
        nome = input("Nome: ")
        doc = int(input("Documento: "))
        hotel.chekout(nome, doc)
        menu()
    except ValueError:
        print("Insira um valor valido")


menu()