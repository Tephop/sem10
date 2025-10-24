from ast import Break, Continue
from typing import Self

class Cajero:
    saldo=1000

    def consultar(self)->float:
        return self.saldo

    def depositar(self, monto)->None:
        while True:
            try:
                monto=input("\nIngrese el monto a depositar: ")
                m=float(monto)

                if m>0:
                    saldo+=m
                    print("\nDeposito exitoso.")
                    break
                else:
                    print("ERROR. Solo se deposita montos mayores a 0.\n")
                    continue

            except ValueError:
                print("ERROR. Solo se permiten numeros.\n")

    def retirar(self,retiro)->None:
        while True:
            try:
                retiro=input("\nIngrese el monto a retirar: ")
                r=float(retiro)

                if r>0:
                    if r>self.saldo:
                        print("\nSaldo insuficiente.")
                        continue
                    else:
                        self.saldo-=r
                        print("\nRetiro exitoso.")
                        break
                else:
                    print("ERROR. Solo se retira montos mayores a 0.\n")
                    continue

            except ValueError:
                print("ERROR. Solo se permiten numeros.\n")
      
