"""
EJERCICIO N° 1
class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura


if __name__ == "__main__":
    
    base = float(input("Ingrese la base del rectángulo: "))
    altura = float(input("Ingrese la altura del rectángulo: "))

    rect = Rectangulo(base, altura)
    print("El área del rectángulo es:", rect.area())



# EJERCICIO N° 2
class Mate:
    def __init__(self, n):
        self.n = n                      
        self.cebadas_restantes = n       
        self.estado = "vacío"            

    def cebar(self):
        if self.estado == "lleno":
            print("¡CUIDADO! ¡TE QUEMASTE!")
        else:
            self.estado = "lleno"

    def beber(self):
        if self.estado == "vacío":
            print("¡EL MATE ESTA VACIO!")
        else:
            self.estado = "vacío"
            if self.cebadas_restantes > 0:
                self.cebadas_restantes -= 1
            else:
                print("ADVERTENCIA: EL MATE ESTA LAVADO.")

if __name__ == "__main__":
    mate = Mate(3)  

    try:
        mate.cebar()
        mate.beber()
        mate.cebar()
        mate.beber()
        mate.cebar()
        mate.beber()
        mate.cebar()
        mate.beber()  
    except Exception as e:
        print(e)

    print("CEBADAS RESTANTES:", mate.cebadas_restantes)


# EJERCICIO N° 3

class Corcho:
    def __init__(self, bodega: str):
        self.bodega = bodega

    def __str__(self):
        return f"CORCHO DE BODEGA {self.bodega}"


class Botella:
    def __init__(self, corcho: Corcho = None):
        self.corcho = corcho

    def esta_tapada(self):
        return self.corcho is not None


class Sacacorchos:
    def __init__(self):
        self.corcho = None

    def destapar(self, botella: Botella):
        if not botella.esta_tapada():
            print("⚠️  LA BOTELLA YA ESTA DESTAPADA.")
            return
        if self.corcho is not None:
            print("⚠️ EL SACACORCHOS YA TIENE UN CORCHO.")
            return
        
        
        corcho_extraido = botella.corcho
        self.corcho = corcho_extraido
        botella.corcho = None
        print(f"✅ SE DESTAPÓ LA BOTELLA Y SE OBTUVO {corcho_extraido}")

    def limpiar(self):
        if self.corcho is None:
            print("⚠️ NO HAY CORCHO EN EL SACACORCHOS PARA LIMPIAR.")
            return
        
        print(f"🧹 SE LIMPIÓ EL SACACORCHOS, SE QUITÓ EL {self.corcho}")
        self.corcho = None

corcho = Corcho("EL TONEL DE QUEBRACHO")
botella = Botella(corcho)
sacacorchos = Sacacorchos()

sacacorchos.destapar(botella)   
sacacorchos.limpiar()           
sacacorchos.destapar(botella)   

# EJERCICIO N° 4
class Restaurante:
    def __init__(self, restaurante_nombre, tipo_comida):
        self.restaurante_nombre = restaurante_nombre
        self.tipo_comida = tipo_comida

    def describir_restaurante(self):
        print(f"🍽️  RESTAURANTE : {self.restaurante_nombre}")
        print(f"🍕 TIPO DE COMIDAS : {self.tipo_comida}")

    def abrir_restaurante(self):
        print(f"🍴 EL RESTAURANTE {self.restaurante_nombre} AHORA ESTÁ ABIERTO.")

class Heladeria(Restaurante):
    def __init__(self, restaurante_nombre, tipo_comida, sabores):
        super().__init__(restaurante_nombre, tipo_comida)
        self.sabores = sabores

    def mostrar_sabores(self):
        print("🍦 SABORES DISPONIBLES :")
        for sabor in self.sabores:
            print(f"- {sabor}")

heladeria = Heladeria("ÁNDALE", "POSTRES Y HELADOS", 
                      ["CHOCOLATE NINO", "PISTACHO", "FRUTOS DEL BOSQUE", "MENTA GRANIZADA"])

heladeria.describir_restaurante()
heladeria.abrir_restaurante()
heladeria.mostrar_sabores()


# EJERCICIO N° 5

class Personaje:
    def __init__(self, vida, posicion, velocidad):
        self.vida = vida
        self.posicion = posicion  
        self.velocidad = velocidad

    def recibir_ataque(self, cantidad):
        self.vida -= cantidad
        print(f"⚔️  EL PERSONAJE RECIBIÓ {cantidad} DE DAÑO. VIDA RESTANTE: {self.vida}")
        if self.vida <= 0:
            print("💀 EL PERSONAJE HA MUERTO.")

    def mover(self, direccion):
         
        if direccion == "izquierda":
            self.posicion -= self.velocidad
        elif direccion == "derecha":
            self.posicion += self.velocidad
        elif direccion == "arriba":
            self.posicion += self.velocidad
        elif direccion == "abajo":
            self.posicion -= self.velocidad
        print(f"🚶 EL PERSONAJE SE MOVIÓ HACIA {direccion}. NUEVA POSICIÓN : {self.posicion}")


class Soldado(Personaje):
    def __init__(self, vida, posicion, velocidad, ataque):
        super().__init__(vida, posicion, velocidad)
        self.ataque = ataque

    def atacar(self, otro_personaje):
        print(f"🔫 EL SOLDADO ATACA CAUSANDO {self.ataque} DE DAÑO.")
        otro_personaje.recibir_ataque(self.ataque)


class Campesino(Personaje):
    def __init__(self, vida, posicion, velocidad, cosecha):
        super().__init__(vida, posicion, velocidad)
        self.cosecha = cosecha

    def cosechar(self):
        print(f"🌾 EL CAMPESINO COSECHÓ {self.cosecha} UNIDADES.")
        return self.cosecha


try:
    soldado = Soldado(vida=80, posicion=1, velocidad=10, ataque=10)
    campesino = Campesino(vida=50, posicion=5, velocidad=5, cosecha=10)

    soldado.mover("derecha")
    campesino.mover("izquierda")

    soldado.atacar(campesino)   
    campesino.cosechar()        

    soldado.atacar(campesino)
    soldado.atacar(campesino)

except Exception as e:
    print("ERROR:", e)

    
# EJERCICIO N° 6

class Usuario:
    def __init__(self, nombre, apellido, edad, correo, ciudad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.correo = correo
        self.ciudad = ciudad

    def describir_usuario(self):
        print("📋 PERFIL DE USUARIO :")
        print(f"NOMBRE : {self.nombre} {self.apellido}")
        print(f"EDAD : {self.edad} AÑOS")
        print(f"CORREO : {self.correo}")
        print(f"CIUDAD : {self.ciudad}")
        print("-" * 30)

    def saludar_usuario(self):
        print(f"👋 HOLA {self.nombre}, ¡BIENVENIDO DE NUEVO!\n")


usuario1 = Usuario("Jorge Omar", "Pedraza", 52, "pedrazajorge@live.com.ar", "Salta - Argentina")
usuario2 = Usuario("Emmanuel", "Rivadeneira", 18, "Emmarivadeneira@gmail.com", "Buenos Aires - Argentina")
usuario3 = Usuario("Pedro Alberto", "Casasola", 28, "casasolapedroa@gmail.com", "Yacuiba - Bolivia")
usuario4 = Usuario("Nicolas", "Figueroa", 27, "nicolasfigue@hotmail.com", "Valparaiso - Chile")

usuarios = [usuario1, usuario2, usuario3, usuario4]
for u in range (len(usuarios)):
    usuarios[u].describir_usuario()
    usuarios[u].saludar_usuario()


# EJERCICIO N° 7
class Usuario:
    def __init__(self, nombre, apellido, edad, correo, ciudad, es_admin=False):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.correo = correo
        self.ciudad = ciudad
        self.es_admin = es_admin

    def describir_usuario(self):
        print("📋 PERFIL DE USUARIO:")
        print(f"NOMBRE : {self.nombre} {self.apellido}")
        print(f"EDAD : {self.edad}")
        print(f"CORREO : {self.correo}")
        print(f"CIUDAD : {self.ciudad}")
        if self.es_admin:
            estado_admin = "si"
        else:
            estado_admin = "no"
        print(f"ADMINISTRADOR : {estado_admin}")
        print("-" * 30)

    def saludar_usuario(self):
        print(f"👋 HOLA {self.nombre}, ¡BIENVENIDO DE NUEVO!\n")


class Admin(Usuario):
    def __init__(self, nombre, apellido, edad, correo, ciudad, privilegios):
        super().__init__(nombre, apellido, edad, correo, ciudad, es_admin=True)
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        print("🔑 PRIVILEGIOS DEL ADMINISTRADOR :")
        for p in self.privilegios:
            print(f"- {p}")
        print("-" * 30)

admin1 = Admin(
    "Jorge Omar", "Pedraza", 52, "pedrazajorge@live.com.ar", "Salta - Argentina",
    ["PUEDE POSTEAR EN EL FORO", "PUEDE BORRAR UN POST", "PUEDE BANEAR USUARIOS", "PUEDE NAVEGAR SIN RESTRICCIONES"]
)

admin1.describir_usuario()
admin1.saludar_usuario()
admin1.mostrar_privilegios()



# EJERCICIO N° 8
class Usuario:
    def __init__(self, nombre, apellido, edad, correo, ciudad, es_admin=False):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.correo = correo
        self.ciudad = ciudad
        self.es_admin = es_admin

    def describir_usuario(self):
        print("📋 PERFIL DE USUARIO:")
        print(f"NOMBRE : {self.nombre} {self.apellido}")
        print(f"EDAD : {self.edad}")
        print(f"CORREO : {self.correo}")
        print(f"CIUDAD : {self.ciudad}")
        estado_admin = "sí" if self.es_admin else "no"
        print(f"ADMINISTRADOR : {estado_admin}")
        print("-" * 50)

    def saludar_usuario(self):
        print(f"👋 HOLA {self.nombre}, ¡BIENVENIDO DE NUEVO!\n")


class Privilegios:
    def __init__(self, privilegios=None):
        if privilegios is None:
            privilegios = []
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        print("🔑 PRIVILEGIOS DEL ADMINISTRADOR :")
        if self.privilegios:
            for p in self.privilegios:
                print(f"- {p}")
        else:
            print("ESTE USUARIO NO TIENE PRIVILEGIOS ASIGNADOS.")
        print("-" * 50)


class Admin(Usuario):
    def __init__(self, nombre, apellido, edad, correo, ciudad, privilegios):
        super().__init__(nombre, apellido, edad, correo, ciudad, es_admin=True)
        self.privilegios = Privilegios(privilegios)

try:
    admin1 = Admin(
        "Jorge Omar", "Pedraza", 52, "pedrazajorge@live.com.ar", "Salta - Argentina",
        ["PUEDE POSTEAR EN EL FORO", "PUEDE BORRAR UN POST", "PUEDE BANEAR USUARIOS", "PUEDE NAVEGAR SIN RESTRICCIONES"])

    admin1.describir_usuario()
    admin1.saludar_usuario()
    admin1.privilegios.mostrar_privilegios()

except AttributeError as e:
    print(f"⚠️ ERROR DE ATRIBUTO : {e}")
except TypeError as e:
    print(f"⚠️ ERROR DE TIPO : {e}")
except Exception as e:
    print(f"⚠️ OCURRIO UN ERROR INESPERADO : {e}")

"""

# EJERCICIO N° 9
# ARCHIVO restaurante.py y main.py

#EJERCICIO N° 10


