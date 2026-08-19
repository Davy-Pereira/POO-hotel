
class Hotel:
    def __init__(self):
        self.__clientes = [#{
        #     "Cliente" : "Junior",
        #     "documento" : 22222222222,
        #     "Está no hotel" : True
        # },

        # {
        #     "Cliente" : "Ronald",
        #     "documento" : 11111111111,
        #     "Está no hotel" : False
        # }
    
    ]

    def novo_cliente(self, cliente: str, documento: int) -> list | None:
        for client_list in self.__clientes:
            if client_list["documento"] == documento:
                raise TypeError(f"{cliente} já esta cadastrado no sistema")

        self.__clientes.append({
            "Cliente" : cliente,
            "documento" : documento,
            "Está no hotel" : False
        })

    def cheking(self, cliente: str, documento: int) -> None:
        for clientes in self.__clientes:
            if clientes["Cliente"] == cliente and clientes["documento"] == documento and clientes["Está no hotel"] == False:
                clientes["Está no hotel"] = True
                return True
        raise TypeError("Cliente não cadastrado ou ja esta no hotel")

    def chekout(self, cliente: str, documento: int) -> None:
        for clientes in self.__clientes:
            if clientes["Cliente"] == cliente and clientes["documento"] == documento and clientes["Está no hotel"] == True:
                clientes["Está no hotel"] = False
                return False
        raise TypeError("Cliente não cadastrado ou ja fez chekout")

    def show_clients(self):
        print(self.__clientes)

    


