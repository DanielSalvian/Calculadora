class controllersw:

    def run(self):
        
        print("Soma = a")
        print("Subtração = b")
        print("Multiplicação = c")
        print("Divisão = d")
        print("Sair = x")

        option = input("Digite uma opção: ")

        if option not in ["a", "b", "c", "d","x"]:
            print("Essa letra não é válida, tente novamente!")
            return self.run()

        return option