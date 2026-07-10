total = 0
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio']
}
inventario = {
    'G001': [9990, 71]
}
def leer_opcion():
    try:
        return int(input("Ingrese opción: "))
    except ValueError:
        print("Debe ingresar un número entero")
    return 0

def validar_codigo(codigo, juegos):
    return codigo.upper() in juegos

def stock_plataforma(plataforma, juegos, inventario):
    total = 0
    encontrado = False
    for cod, datos in juegos.items():
            if datos[1].lower() == plataforma.lower():
                total += inventario[cod][1]
                encontrado = True
    if encontrado:
        print(f"El total de stock disponible es: {total}")
    else:
        print("Plataforma no encontrada.")

def eliminar_juego(codigo, juegos, inventario):
    if validar_codigo(codigo, juegos):
        codigo_key = next(c for c in juegos if c.lower() == codigo.lower())
        del juegos[codigo_key]
        del inventario[codigo_key]
        print("Juego eliminado")
    else:
        print("El código no existe")

def main():
    juegos = {'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio']}
    inventario = {'G001': [9990, 71]}

while True:
    print("\n== MENÚ PRINCIPAL ==\n1. Stock por plataforma\n2. Búsqueda por precio\n3. Actualizar precio\n4. Agregar juego\n5. Eliminar juego\n6. Salir")
    opc = leer_opcion()

    match opc:
        case 1:
            plat = input("Ingrese plataforma: ")
            stock_plataforma(plat, juegos, inventario)
        case 2:
            print("Funcionalidad en desarrollo")
        case 3:
            print("Funcionalidad en desarrollo")
        case 4:
            print("Funcionalidad en desarrollo")
        case 5:
            cod = input("Ingrese código a eliminar: ")
            eliminar_juego(cod, juegos, inventario)
        case 6:
            print("Programa finalizado.")
            break
        case _:
            print("Opción inválida")

if __name__ == "__main__":
    main()