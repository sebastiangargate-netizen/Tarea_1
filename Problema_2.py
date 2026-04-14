import math

def modulo_vector(vx, vy, vz):
    """
    Calcula el módulo de un vector en 3 dimensiones.
    
    Parámetros:
    vx (float): Componente x del vector.
    vy (float): Componente y del vector.
    vz (float): Componente z del vector.
    
    Retorna:
    float: El módulo del vector redondeado a dos decimales.
    """
    return round(math.sqrt(vx**2 + vy**2 + vz**2), 2)

if __name__ == "__main__":
    vx = float(input("Introduce la componente x del vector: "))
    vy = float(input("Introduce la componente y del vector: "))
    vz = float(input("Introduce la componente z del vector: "))
    resultado = modulo_vector(vx, vy, vz)
    print(f"El módulo del vector es: {resultado}")