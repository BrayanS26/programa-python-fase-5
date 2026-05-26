# Mostrar información del estudiante
print(f"Nombre del estudiante: Brayan Ulloa")
print(f"Grupo: 213022B_2201")
print(f"Programa: Fundamentos de programación")
print(f"Código Fuente: 1226")

# Matriz de películas
videoteca = [
    ["Avatar", 2022, 9, "Ciencia ficción"],
    ["Titanic", 1997, 8, "Drama"],
    ["Mario Bros", 2023, 7, "Animación"],
    ["Oppenheimer", 2023, 10, "Historia"],
    ["Deadpool", 2016, 8, "Acción"],
    ["Barbie", 2023, 9, "Comedia"],
    ["Interstellar", 2014, 10, "Ciencia ficción"]
]

# Función para contar títulos
def contar_titulos(matriz, calificacion_minima, anio_limite):
    
    contador = 0

    for titulo in matriz:
        
        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]

        # Verificar condiciones
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador

# Validar calificación mínima
while True:
    try:
        calificacion_minima = int(input("\nIngrese calificación mínima: "))
        
        if calificacion_minima < 1 or calificacion_minima > 10:
            print("La calificación debe estar entre 1 y 10")
        else:
            break

    except:
        print("Ingrese un número válido")

# Validar año límite
while True:
    try:
        anio_limite = int(input("Ingrese año límite: "))
        
        if anio_limite < 1900:
            print("Ingrese un año válido")
        else:
            break

    except:
        print("Ingrese un número válido")

# Llamar función
resultado = contar_titulos(videoteca, calificacion_minima, anio_limite)

# Mostrar resultado
print("\n--- RESULTADO ---")
print(f"Títulos que cumplen las condiciones: {resultado}")
