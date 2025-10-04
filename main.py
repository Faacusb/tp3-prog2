from empleado import Empleado

# Crear empleado
empleado01 = Empleado('Lionel', 'Messi')

# Establecer número de legajo
empleado01.establecerNumeroLegajo(10)

# Mostrar los datos del empleado
print('---Datos del empleado---')
print(f"Legajo: {empleado01.obtenerNumeroLegajo()}")
print(f"Nombres: {empleado01.obtenerNombres()}")
print(f"Apellidos: {empleado01.obtenerApellidos()}")
print(f"Estado: {empleado01.obtenerEstado()}")

# baja de estado
empleado01.establecerEstado(Empleado.ESTADO_BAJA)
print('\n---Despues del cambio de estado---')
print(empleado01)

# alta de estado
empleado01.establecerEstado(Empleado.ESTADO_ALTA)
print(empleado01)
