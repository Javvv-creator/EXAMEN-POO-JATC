# import
import math

# clase base
class Figura():
    def __init__(self, nombre):
        self.nombre = nombre

    def area(self):
        pass

    def perimetro(self):
        pass

# rectagulo
class Rectangulo(Figura):
    def __init__(self, base, altura):
        super().__init__("Rectangulo")
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura

    def perimetro(self):
        return 2* self.base * 2

    def resumen (self):
        return f"{self.nombre}, area: {self.base}, base: {self.altura}"

    
# circulo
class Circulo(Figura):
    def __init__(self, radio):
        super().__init__("Circulo")
        self.radio = radio

    def area(self):
        return math.pi * self.radio ** 2

    def perimetro(self):
        return 2 * math.pi * self.radio

    def resumen (self):
        return (f"{self.nombre}, radio: {self.radio}")

    
# ejecutar la figura
def probar(figura):
    print(figura.resumen())
    print(f"area de: {figura.area()}")
    print(f"perimetro de: {figura.perimetro()}")
