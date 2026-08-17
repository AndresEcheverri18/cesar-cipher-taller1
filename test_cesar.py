"""
Pruebas del cifrado César - Evidencia de funcionamiento.

Este script ejecuta 5 pruebas distintas (cifrado y descifrado, con llaves
positivas, negativas, mayores a 26, y validando el caso de uso inverso)
y muestra en consola la evidencia de que el programa funciona
correctamente en ambos sentidos.

Taller 1 - SI3006 Ciberseguridad - Universidad EAFIT
"""

from cesar import cesar_cifrar, cesar_descifrar


def imprimir_prueba(numero, descripcion, texto_original, llave, es_cifrado=True):
    print(f"\n--- PRUEBA {numero}: {descripcion} ---")
    if es_cifrado:
        resultado = cesar_cifrar(texto_original, llave)
        print(f"Texto original : {texto_original}")
        print(f"Llave          : {llave}")
        print(f"Texto cifrado  : {resultado}")
        # Verificación: descifrar el resultado debe devolver el texto original
        verificacion = cesar_descifrar(resultado, llave)
        print(f"Verificación (descifrando de nuevo): {verificacion}")
        assert verificacion == texto_original, "¡Fallo en la verificación!"
        print("Estado: OK, el descifrado del texto cifrado coincide con el original.")
    else:
        resultado = cesar_descifrar(texto_original, llave)
        print(f"Texto cifrado    : {texto_original}")
        print(f"Llave            : {llave}")
        print(f"Texto descifrado : {resultado}")


if __name__ == "__main__":
    print("=" * 60)
    print(" EVIDENCIA DE PRUEBAS - CIFRADO CÉSAR")
    print("=" * 60)

    # Prueba 1: Cifrado básico con llave positiva pequeña
    imprimir_prueba(1, "Cifrado con llave positiva (llave=3)",
                     "Ataque cibernetico en curso", 3)

    # Prueba 2: Cifrado con llave grande (mayor a 26, prueba el módulo)
    imprimir_prueba(2, "Cifrado con llave mayor a 26 (llave=29, equivalente a 3)",
                     "Seguridad EAFIT 2026", 29)

    # Prueba 3: Cifrado con llave negativa
    imprimir_prueba(3, "Cifrado con llave negativa (llave=-5)",
                     "DevSecOps Taller Uno", -5)

    # Prueba 4: Texto con números, símbolos y espacios (no deben alterarse)
    imprimir_prueba(4, "Cifrado de texto con números y símbolos (llave=7)",
                     "Contraseña: Segura#2026!", 7)

    # Prueba 5: Descifrado directo de un mensaje ya cifrado (caso inverso)
    print(f"\n--- PRUEBA 5: Descifrado directo de un mensaje cifrado (llave=10) ---")
    mensaje_cifrado = cesar_cifrar("Flag encontrada con exito", 10)
    print(f"(Mensaje cifrado generado para la prueba: {mensaje_cifrado})")
    imprimir_prueba(5, "Descifrado directo (llave=10)", mensaje_cifrado, 10, es_cifrado=False)

    print("\n" + "=" * 60)
    print(" TODAS LAS PRUEBAS FINALIZARON CORRECTAMENTE")
    print("=" * 60)
