class Empleado:
   
    ESTADO_ALTA = 1
    ESTADO_BAJA = 2

    def __init__(self, nombres: str, apellidos: str):
        self.numeroLegajo = None      # se establece más tarde
        self.nombres = nombres
        self.apellidos = apellidos
        self.estado = Empleado.ESTADO_ALTA  # valor por defecto al crear el empleado


    def establecerNumeroLegajo(self, numero: int):
        self.numeroLegajo = numero

    def establecerNombres(self, nombres: str):
        self.nombres = nombres

    def establecerApellidos(self, apellidos: str):
        self.apellidos = apellidos

    def establecerEstado(self, estado: int):
        self.estado = estado


    def obtenerNumeroLegajo(self) -> int:
        return self.numeroLegajo

    def obtenerNombres(self) -> str:
        return self.nombres

    def obtenerApellidos(self) -> str:
        return self.apellidos

    def obtenerEstado(self) -> int:
        return self.estado

    def __str__(self):
        return f"{self.numeroLegajo} - {self.nombres} {self.apellidos} (Estado: {self.estado})"