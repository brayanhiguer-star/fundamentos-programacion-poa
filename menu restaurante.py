#===============================================================================
#Curso: Fundamentos de Progrmacion
#Fase 5 evaluacion final POA
#
#Problema seleccionado : problema 2 - menu de restaurante con promocion
#Estudiante: Brayan Alexander Higuera Gil
#Grupo: 213022_48
#programa : ingenieria de sistemas
#centro: bucaramanga santander
#===============================================================================

#===============================================================================
 ## funcion  del descuento
#===============================================================================
def calcular_precio_final(categoria_producto, precio_base, categoria_objetivo, umbral_precio):
    """
    Módulo (función) para calcular el precio final de un producto.
    Aplica un 15% de descuento si cumple las condiciones de la promoción.
    """
    descuento = 0.15
    
    # Condición: categoría objetivo coincidente y precio base mayor al umbral
    if categoria_producto.lower() == categoria_objetivo.lower() and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento) 
    else:
        precio_final = precio_base

    return precio_final

##===============================================================================
 ### matriz menu restaurante
#===============================================================================

def mostrar_menu_y_promociones(menu, categoria_promo, umbral_promo):
    """
    Recorre la matriz de menú, procesa los precios y muestra los resultados.
    """
    print("\n " + "="*70) 
    print("      REPORTE DE PRECIOS - MENU RESTAURANTE")
    print("="*71)
    print(f" Promoción activa para : categoría '{categoria_promo}' con precio > ${umbral_promo:,.2f}")
    print(f" Descuento a aplicar : 15%\n")

    # Cabeceras de la tabla de salida
    print(f"{'Producto':<22} | {'Categoría':<15} | {'Precio Base':<15} | {'Precio Final':<15}")
    print("-" * 70)

    # Recorrido de la matriz
    for producto in menu:
        nombre_producto = producto[0]
        categoria_producto = producto[1]
        precio_base = producto[2]

        # Llamar al módulo para calcular el precio final
        precio_final = calcular_precio_final(categoria_producto, precio_base, categoria_promo, umbral_promo)
        
        # Formatear la salida
        print(f"{nombre_producto:<22} | {categoria_producto:<15} | ${precio_base:>13,.2f} | ${precio_final:>13,.2f}")

    print("="*71 + "\n")


##==============================================================================
## bloque pricipal
##===============================================================================


def main():
    # 1. Definición de la matriz (nombre del producto, categoría, precio base)
    menu_restaurante = [
        ["Hamburguesa Clasica", "Comida Rapida", 16000.00],
        ["Pizza love", "Comida Italiana", 15000.00],
        ["Ensalada Cesar", "Comida Saludable", 10000.00],
        ["Sushi ", "Comida Japonesa", 20000.00],
        ["Tacos de la casa", "Comida Mexicana", 8000.00],
        ["Pasta a la Boloñesa", "Comida Italiana", 18000.00]
    ]

    # 2. Definición de parámetros para la promoción
    categoria_promocion = "comida italiana"
    umbral_precio = 12000.00


    # 3. Ejecución del reporte
    mostrar_menu_y_promociones(menu_restaurante, categoria_promocion, umbral_precio)

    # CONGELAR PANTALLA: Esto evita que la consola se cierre sola en Windows
    input("Presiona ENTER para salir...")


if __name__ == "__main__":
    main()
#===========================================================================================================================
## muchas gracias ###