
from restaurante import Restaurante, Heladeria

# Instancia de Restaurante
mi_restaurante = Restaurante("ÁNDALE", "BISTRO, POSTRES Y VINOS")
mi_restaurante.describir_restaurante()
mi_restaurante.abrir_restaurante()

# Instancia de Heladeria
mi_heladeria = Heladeria("TU MOMENTO", "POSTRES Y HELADOS",
                         ["MENTA GRANIZADA", "FRUTOS DEL BOSQUE", "MASCARPONE", "MARRASQUINO AL COGNAC"])
mi_heladeria.describir_heladeria()
mi_heladeria.abrir_heladeria()
mi_heladeria.mostrar_sabores()
