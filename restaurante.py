class Restaurante:
    def __init__(self, restaurante_nombre, tipo_comida):
        self.restaurante_nombre = restaurante_nombre
        self.tipo_comida = tipo_comida

    def describir_restaurante(self):
        print(f"🍽️  RESTAURANTE : {self.restaurante_nombre}, {self.restaurante_nombre}")
        print(f"🍕 TIPO DE COMIDAS : {self.tipo_comida}")

    def abrir_restaurante(self):
        print(f"✅ EL RESTAURANTE {self.restaurante_nombre}, {self.restaurante_nombre}: COCINA ABIERTA LAS 24 HS.")

class Heladeria(Restaurante):
    def __init__(self, restaurante_nombre, tipo_comida, sabores):
        super().__init__(restaurante_nombre, tipo_comida)
        self.sabores = sabores

    def mostrar_sabores(self):
        print("🍦 SABORES DISPONIBLES :")
        for sabor in self.sabores:
            print(f"- {sabor}")
    
    def abrir_heladeria(self):
        print(f"✅ LA HELADERIA: {self.restaurante_nombre}, SE ENCUENTRA ABIERTO HASTA HORAS 00:00.")

    def describir_heladeria(self):
        print(f"🍽️  HELADERIA : {self.restaurante_nombre}")
        print(f"🍕 TIPO DE HELADOS : {self.tipo_comida}")