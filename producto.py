# Ejercicio 1:

class Producto: 
    def __init__(self, nombre: str):
        self.__nombre = nombre
        
    def obtenerNombre(self) -> str:
        return self.__nombre
    
    def __str__(self) -> str:
        return f"Producto: {self.__nombre}"
    
    def __eq__(self, other):
        if not isinstance(other, Producto):
            return False
        return self.__nombre == other.__nombre