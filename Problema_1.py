    
"""
    Calcula la longitud del arco de una circunferencia dado el radio y el ángulo en grados sexagesimales.
    
    Parámetros:
    radio (float): El radio de la circunferencia.
    angulo (float): El ángulo en grados sexagesimales.
    
    Retorna:
    float: La longitud del arco redondeada a dos decimales.
"""
import math

def calcular_longitud_arco(radio, angulo):
    L = radio * angulo * math.pi / 180
    return round(L, 2)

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
    radio = float(input("Introduce el radio: "))
    angulo = float(input("Introduce el ángulo en grados: "))
    resultado = calcular_longitud_arco(radio, angulo)
    print(f"La longitud del arco es: {resultado}")