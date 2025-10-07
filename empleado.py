# Ejercicio 2
class Empleado:
   
    ESTADO_ALTA = 1
    ESTADO_BAJA = 2

# Ejercicio 9. Los atributos de instancia son privados.
    def __init__(self, nombres: str, apellidos: str):
        self.__numeroLegajo = None      # se establece más tarde
        self.__nombres = nombres
        self.__apellidos = apellidos
        self.__estado = Empleado.ESTADO_ALTA  # valor por defecto al crear el empleado. Ejercicio 3


    def establecerNumeroLegajo(self, numero: int):
        self.__numeroLegajo = numero

    def establecerNombres(self, nombres: str):
        self.__nombres = nombres

    def establecerApellidos(self, apellidos: str):
        self.__apellidos = apellidos

    def establecerEstado(self, estado: int):
        self.__estado = estado

    def obtenerNumeroLegajo(self) -> int:
        return self.__numeroLegajo

    def obtenerNombres(self) -> str:
        return self.__nombres

    def obtenerApellidos(self) -> str:
        return self.__apellidos

    def obtenerEstado(self) -> int:
        return self.__estado

# Ejercicio 8
    def __str__(self):
        estado_str = "ALTA" if self.__estado == Empleado.ESTADO_ALTA else "BAJA"
        return f"{self.__numeroLegajo} - {self.__nombres} {self.__apellidos} (Estado: {estado_str})"

    def __eq__(self, other):
        if not isinstance(other, Empleado):
            return False
        return self.__numeroLegajo == other.__numeroLegajo