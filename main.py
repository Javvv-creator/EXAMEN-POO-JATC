from figuras import Rectangulo, Circulo, probar

def menu():
    print("MENU")
    print("1. Rectangulo")
    print("2. Circulo")
    print("3. Salir")

def main():
    while True:
        menu()
        op = input("elija una opcion: ")

        if op == "1":
            base = float(input("Ingrese la base: "))
            altura = float(input("Ingrese la altura: "))
            r = Rectangulo(base, altura)
            probar(r)

        elif op == "2":
            radio = float(input("Ingrese el radio: "))
            c = Circulo(radio)
            probar(c)

        elif op == "3":
            print ("saliendo...")
            break

        else: 
            print("opcion incorrecta")

if __name__ == "__main__":
    main()
  
        
    