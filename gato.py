class gato():
    def __init__(self, nombre, color_pelo, color_ojo, cansancio, hambre):
        self.nombre = "Garfield"
        self.color_pelo = "Marron"
        self.color_ojo = "Celeste"
        self.cansancio = "no"
        self.hambre = "si"

    def comer(self):
        if self.hambre == "si":
            print("tengo hambre")

        else:
            print("estoy satisfecho")   
    

    def dormir(self):
        if self.cansancio == "si":
            print("Estoy cansado, me voy a dormir")

        else:
            print("Quiero seguir jugando")   
        

    def acariciar(self, acariciar):
        print ("Quiero que me acaricies")
        

    def jugar(self):
        print("Quiero jugar")

gatillo = gato("garfiel", "marron", "gris", "si", "si")
gatillo.dormir("si")