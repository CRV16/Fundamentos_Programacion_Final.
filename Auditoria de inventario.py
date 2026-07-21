# Curso: Fundamentos de programación
# Fae 5 - Evaluacion Final POA
# Problema seleccionado: Auditoria de inventario

# Funcion para determinar la cantidad exacta a pedir para un articulo
def calcula_cantidad_a_pedir(articulo):
    # Desempaquetamos los valores de la lista del articulo
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]
    stock_maximo = articulo[4]
    
    # Logica de negocio especificada en la guia del problema
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0

    return cantidad_a_pedir

# Funcion principal que coordina la ejecucion del programa
def main():
    print("Auditoria de Inventario")
    
    #Requisito: Crear una matriz con al mens 5 articulos
    # Estructura de la matriz: [codigo, nombre, stock_actual, stock_minimo, stock_maximo]

    matriz_inventario = [
        [1, "Cuaderno Cuadriculado", 5, 10, 20],
        [2, "Boligrafor Tinta Negra", 15, 10, 30],
        [3, "Carpeta Plástica Oficio", 8, 10, 25],
        [4, "Resma de Papel Carta", 12, 10, 20],
        [5, "Caja de Lápices Nr2", 3, 10, 15]
    ]

    # Iteramos sobre cada articulo para calcular la cantidad a pedir
    for articulo in matriz_inventario:
        nombre_articulo = articulo[1]
        print(f"Articulo: {nombre_articulo}")

        cantidad_final = calcula_cantidad_a_pedir(articulo)
        print(f"Codigo: {articulo[0]}, Nombre: {articulo[1]}, Cantidad a pedir: {cantidad_final}")

    print("Auditoria de inventario finalizada con exito.")

# Llamamos a la funcion principal para ejecutar el programa
if __name__ == "__main__":
    main()