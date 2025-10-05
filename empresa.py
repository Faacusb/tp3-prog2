#Ejercicio 4
from producto import Producto
from empleado import Empleado

class Empresa:
    def __init__(self, razonSocial: str):
        self.razonSocial = razonSocial
        self.empleados = []  # lista para almacenar empleados
        self.productos = []  # lista para almacenar productos

    def establecerRazonSocial(self, razonSocial: str):
        self.razonSocial = razonSocial

    def agregarProducto(self, producto):
        self.productos.append(producto)
    
    def removerProducto(self, producto):
        self.productos.remove(producto)

def altaEmpleado(self, empleado: Empleado):
    # Obtener el número de legajo máximo actual. Ejercicio 5
    legajos = [e.obtenerNumeroLegajo() for e in self.empleados if e.obtenerNumeroLegajo() is not None]
    max_legajo = max(legajos) if legajos else 0
    # Asignar el siguiente número de legajo
    empleado.establecerNumeroLegajo(max_legajo + 1)
    # Asignar estado de alta
    empleado.establecerEstado(Empleado.ESTADO_ALTA)
    # Agregar a la lista de empleados
    self.empleados.append(empleado)

def bajaEmpleado(self, empleado: Empleado):
    empleado.establecerEstado(Empleado.ESTADO_BAJA)

    def obtenerRazonSocial(self) -> str:
        return self.razonSocial
    
    def obtenerProductos(self) -> list:
        return self.productos
    
    def obtenerEmpleadosDeAlta(self) -> list:
        empleados_alta = [empleado for empleado in self.empleados if empleado.obtenerEstado() == Empleado.ESTADO_ALTA]
        return empleados_alta
    
    def obtenerEmpleadosDeBaja(self) -> list:
        empleados_baja = [empleado for empleado in self.empleados if empleado.obtenerEstado() == Empleado.ESTADO_BAJA]
        return empleados_baja
    
    def obtenerEmpleadosHistorico(self) -> list:
        return self.empleados      