peliculas = {
  "P101": ["Luz de Otoño", "drama", 110, "B", "Español", False],
  "P102": ["Noche Neón", "acción", 125, "C", "Ingles", True],
  "P103": ["Planeta Agua", "documental", 90, "A", "Español", False],
  "P104": ["Risa Total", "comedia", 105, "A", "Español", True],
  "P105": ["Código Zero", "thriller", 118, "C", "Ingles", True],
  "P106": ["Viaje Lunar", "ciencia ficción", 132, "B", "Ingles", False],

}

cartelera = {
  "P101": [5990, 40],
  "P102": [7990, 0],
  "P103": [4990, 25],
  "P104": [6990, 12],
  "P105": [8990, 8],
  "P106": [7490, 3],
}

def cupos_genero():
  genero = input("Ingrese genero a consultar: ").lower()
  total_cupos = 0
  encontrado = False
   
  for codigo, datos in peliculas.items():
    if datos[1].lower() == genero:
      total_cupos += cartelera[codigo][1]
      encontrado = True
  if encontrado:
    print(f"Cupos disponibles del genero: '{genero}' es: {total_cupos}")
  else:
    print("No se encontraron películas de ese género.")



def busqueda_precio():
  try:
    p_min = int(input("Ingrese precio mínimo: "))
    p_max = int(input("Ingrese precio máximo: "))
    encontrado = False
    for codigo, datos in cartelera.items():
      precio = datos[0]
      if p_min <= precio <= p_max:
        titulo = peliculas[codigo][0]
        print(f"Código: {codigo}, Película: {titulo}, Precio: ${precio}")
        encontrado = True
    if not encontrado:
      print("No se encontraron películas en ese rango de precios.")
  except ValueError:
    print("Debe ingresar valores enteros.")

def actualizar_precio():
  while True:
    codigo = input("Ingrese código de película: ").upper()
    if codigo in cartelera:
      try:
        nuevo_precio = int(input("Ingrese nuevo precio: "))
        if nuevo_precio < 0:
          print("El precio no puede ser negativo.")
          continue
        cartelera[codigo][0] = nuevo_precio
        print("Precio actualizado correctamente.")
      except ValueError:
        print("Debe ingresar un valor entero.")
    else:
      print("El código no existe.")
    confirmacion = input("¿Desea actualizar otro precio? (S/N): ").lower()
    if confirmacion != "s":
      break



def agregar_pelicula():
  codigo = input("Ingrese el código de la nueva película: ").upper()
  if codigo in peliculas:
    print("El código ya existe.")
    return
  titulo = input("Ingrese título: ").capitalize()
  genero = input("Ingrese género: ").lower()
  while True:
    try:
      duracion = int(input("Ingrese duración en minutos: "))
      if duracion > 0: break
      print("La duración debe ser mayor a 0.")
    except ValueError: print("Ingrese un número válido.")
  clasificacion = input("Ingrese clasificación (Ej. A, B, C): ").upper()
  idioma = input("Ingrese idioma: ").capitalize()
  while True:
    es_3d_input = input("¿Es 3D? (s/n): ").lower()
    if es_3d_input in ['s', 'n']:
      es_3d = (es_3d_input == 's')
      break
    print("Ingrese 's' o 'n'.")
     
  while True:
    try:
      precio = int(input("Ingrese el precio: "))
      if precio >= 0: break
      print("El precio no puede ser menor a 0.")
    except ValueError: print("Ingrese un valor entero válido.")

  while True:
    try:
      cupos = int(input("Ingrese cupos disponibles: "))
      if cupos >= 0: 
        break
      print("El cupo no puede ser menor a 0.")
    except ValueError: print("Ingrese un valor entero válido.")

  peliculas[codigo] = [titulo, genero, duracion, clasificacion, idioma, es_3d]
  cartelera[codigo] = [precio, cupos]
  print("Película agregada")



def eliminar_pelicula():
  codigo = input("Ingrese el código de la película a eliminar: ").upper()
  if codigo in peliculas:
    del peliculas[codigo]
    del cartelera[codigo]
    print(f"Película '{codigo}' eliminada.")
  else:
    print("El código no existe.")



def leer_opcion():
  while True:
    print("\n========= Menú Principal =========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("==================================")
    
    opc = input("Ingrese una opción (1-6): ") 

    if opc == "1":
      cupos_genero()
    elif opc == "2":
      busqueda_precio()
    elif opc == "3":
      actualizar_precio()
    elif opc == "4":
      agregar_pelicula()
    elif opc == "5":
      eliminar_pelicula()
    elif opc == "6":
      print("Programa terminadp")
      break

    else:
      print("Opción inválida. Por favor, ingrese un número del 1 al 6.")

if __name__ == "__main__":
  leer_opcion()