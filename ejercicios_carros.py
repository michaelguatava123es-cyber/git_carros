class Vehiculo:

    def __init__(self, marca, modelo, linea, velocidad):
        self.marca = marca
        self.modelo = modelo
        self.linea = linea
        self.velocidad = velocidad

    def mostrar_info(self):
        print("Marca:", self.marca)
        print("Modelo:", self.modelo)
        print("Linea:", self.linea)

    def acelerar(self):
        print("El vehículo acelera a", self.velocidad, "km/h")


class Carro(Vehiculo):

    def tipo(self):
        print("Este es un carro")


class Carraso(Vehiculo):

    def tipo(self):
        print("Este es un carraso")


class CarroCarreras(Vehiculo):

    def tipo(self):
        print("Este es un carro de carreras")

car1 = Carro("Nissan", "Skyline", "GTR R34", 130)
car2 = Carraso("Dodge", "Viper", "Venom 800", 150)
car3 = CarroCarreras("Honda", "Civic", "Type R 2020", 200)

vehiculos = [car1, car2, car3]

for v in vehiculos:
    v.mostrar_info()
    v.tipo()
    v.acelerar()
    print("-------------------")