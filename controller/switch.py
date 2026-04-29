from controller.controller import controllersw

from modules.divisao import funcdiv
from modules.multiplicacao import funcmult
from modules.subtracao import funcsubt
from modules.soma import funcsoma


class switchnum:

    def switch(self):

        controller = controllersw()

        while True:
            option = controller.run()

            if option == "x":
                return "Saindo..."

            num1 = float(input("Digite o 1º número: "))
            num2 = float(input("Digite o 2º número: "))

            if option == "a":
                soma = funcsoma()
                print(soma.soma(num1, num2))

            elif option == "b":
                subt = funcsubt()
                print(subt.subt(num1, num2))

            elif option == "c":
                mult = funcmult()
                print(mult.mult(num1, num2))

            elif option == "d":
                div = funcdiv()
                print(div.divisao(num1, num2))