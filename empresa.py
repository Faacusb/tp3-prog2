#Ejercicio 4
from producto import Producto
from empleado import Empleado

# Ejercicio 9. Los atributos de instancia son privados.
class Empresa:
    def __init__(self, razonSocial: str):
        self.__razonSocial = razonSocial
        self.__empleados = []  # lista para almacenar empleados
        self.__productos = []  # lista para almacenar productos

    def establecerRazonSocial(self, razonSocial: str):
        self.__razonSocial = razonSocial

    def agregarProducto(self, producto):
        self.__productos.append(producto)
    
    def removerProducto(self, producto):
        self.__productos.remove(producto)

    def altaEmpleado(self, empleado: Empleado):
        # Obtener el número de legajo máximo actual. Ejercicio 5
        legajos = [e.obtenerNumeroLegajo() for e in self.__empleados if e.obtenerNumeroLegajo() is not None]
        max_legajo = max(legajos) if legajos else 0
        # Asignar el siguiente número de legajo
        empleado.establecerNumeroLegajo(max_legajo + 1)
        # Asignar estado de alta
        empleado.establecerEstado(Empleado.ESTADO_ALTA)
        # Agregar a la lista de empleados
        self.__empleados.append(empleado)

# Ejercicio 6
    def bajaEmpleado(self, empleado: Empleado):
        for e in self.__empleados:
            if e == empleado: 
                e.establecerEstado(Empleado.ESTADO_BAJA)

    def obtenerRazonSocial(self) -> str:
        return self.__razonSocial
    
    def obtenerProductos(self) -> list:
        return self.__productos
    
    # Ejercicio 7
    def obtenerEmpleadosDeAlta(self) -> list:
        empleados_alta = [empleado for empleado in self.__empleados if empleado.obtenerEstado() == Empleado.ESTADO_ALTA]
        return empleados_alta
    
    def obtenerEmpleadosDeBaja(self) -> list:
        empleados_baja = [empleado for empleado in self.__empleados if empleado.obtenerEstado() == Empleado.ESTADO_BAJA]
        return empleados_baja
    
    def obtenerEmpleadosHistorico(self) -> list:
        return self.__empleados   

# Ejercicio 8
    def __str__(self):
        texto = f"Empresa: {self.__razonSocial}\n"
        texto += "\n--- Productos ---\n"
        if self.__productos:
            texto += "\n".join(str(p) for p in self.__productos)
        else:
            texto += "Sin productos registrados."
        texto += "\n\n--- Empleados en estado ALTA ---\n"
        empleados_alta = self.obtenerEmpleadosDeAlta()
        if empleados_alta:
            texto += "\n".join(str(e) for e in empleados_alta)
        else:
            texto += "Sin empleados activos."
        return texto

    def __eq__(self, other):
        if not isinstance(other, Empresa):
            return False
        return self.__razonSocial == other.__razonSocial   