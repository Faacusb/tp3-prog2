# Ejercicio 10
from empresa import Empresa
from empleado import Empleado
from producto import Producto

#crear empresa
empresa1 = Empresa('Fravega')
empresa2 = Empresa('Mercado Libre SRL')

#creacion productos

prod1 = Producto('Notebook Gamer G15')
prod2 = Producto('Teclado Logitech Mx Keys')
prod3 = Producto('Monitor Lg UltraGear')
prod4 = Producto('Silla ergonomica')


#agregar productos

empresa1.agregarProducto(prod1)
empresa1.agregarProducto(prod2)
empresa2.agregarProducto(prod3)
empresa2.agregarProducto(prod4)


# Crear empleado
empleado01 = Empleado('Lionel', 'Messi')
empleado02 = Empleado('Angel', 'Di Maria')
empleado03 = Empleado('Dibu', 'Martinez')
empleado04 = Empleado('Rodrigo', 'De Paul')
empleado05 = Empleado('Enzo', 'Fernandez')
empleado06 = Empleado('Julian', 'Alvarez')

#dar de alta empleado

empresa1.altaEmpleado(empleado01)
empresa1.altaEmpleado(empleado02)
empresa1.altaEmpleado(empleado03)

empresa2.altaEmpleado(empleado04)
empresa2.altaEmpleado(empleado05)
empresa2.altaEmpleado(empleado06)


# baja de estado empleado
empresa1.bajaEmpleado(empleado02)
empresa1.bajaEmpleado(empleado03)


# Mostrar la información de ambas empresas
print("\n--- INFORMACIÓN DE EMPRESAS ---\n")
print(empresa1)
print("\n-----------------------------\n")
print(empresa2)