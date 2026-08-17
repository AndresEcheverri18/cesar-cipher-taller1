"""
Cifrado y Descifrado César
Taller 1 - SI3006 Ciberseguridad - Universidad EAFIT

Este script permite cifrar y descifrar texto utilizando el método
criptográfico César, permitiendo al usuario escoger la llave numérica
(el desplazamiento) para cifrar o descifrar la información.

Autor: Andrés David Echeverri Barrientos
"""

import string


def cesar_cifrar(texto: str, llave: int) -> str:
    """
    Cifra un texto usando el cifrado César con la llave (desplazamiento) dada.

    - Las letras mayúsculas y minúsculas se desplazan dentro de su propio
      alfabeto (A-Z / a-z), preservando el caso original.
    - Los caracteres que no son letras (números, espacios, signos de
      puntuación) se dejan sin modificar.
    - La llave puede ser cualquier número entero, positivo o negativo;
      internamente se normaliza con módulo 26.

    Args:
        texto: Texto plano a cifrar.
        llave: Desplazamiento numérico (llave) del cifrado César.

    Returns:
        El texto cifrado.
    """
    resultado = []
    desplazamiento = llave % 26

    for caracter in texto:
        if caracter in string.ascii_uppercase:
            posicion = (ord(caracter) - ord('A') + desplazamiento) % 26
            resultado.append(chr(posicion + ord('A')))
        elif caracter in string.ascii_lowercase:
            posicion = (ord(caracter) - ord('a') + desplazamiento) % 26
            resultado.append(chr(posicion + ord('a')))
        else:
            # Caracteres no alfabéticos (números, espacios, símbolos) no se modifican
            resultado.append(caracter)

    return "".join(resultado)


def cesar_descifrar(texto: str, llave: int) -> str:
    """
    Descifra un texto que fue cifrado con el cifrado César usando la misma
    llave. Es equivalente a cifrar con el desplazamiento inverso (-llave).

    Args:
        texto: Texto cifrado a descifrar.
        llave: Llave numérica que se usó originalmente para cifrar.

    Returns:
        El texto plano (descifrado).
    """
    return cesar_cifrar(texto, -llave)


def menu():
    print("=" * 50)
    print("   CIFRADO Y DESCIFRADO CÉSAR")
    print("=" * 50)
    print("1. Cifrar texto")
    print("2. Descifrar texto")
    print("3. Salir")
    print("=" * 50)


def main():
    while True:
        menu()
        opcion = input("Seleccione una opción (1-3): ").strip()

        if opcion == "1":
            texto = input("Ingrese el texto a cifrar: ")
            try:
                llave = int(input("Ingrese la llave numérica: ").strip())
            except ValueError:
                print("\n[ERROR] La llave debe ser un número entero.\n")
                continue
            cifrado = cesar_cifrar(texto, llave)
            print(f"\nTexto original : {texto}")
            print(f"Llave usada    : {llave}")
            print(f"Texto cifrado  : {cifrado}\n")

        elif opcion == "2":
            texto = input("Ingrese el texto a descifrar: ")
            try:
                llave = int(input("Ingrese la llave numérica: ").strip())
            except ValueError:
                print("\n[ERROR] La llave debe ser un número entero.\n")
                continue
            descifrado = cesar_descifrar(texto, llave)
            print(f"\nTexto cifrado   : {texto}")
            print(f"Llave usada     : {llave}")
            print(f"Texto descifrado: {descifrado}\n")

        elif opcion == "3":
            print("\n¡Hasta luego!")
            break

        else:
            print("\n[ERROR] Opción no válida, intente de nuevo.\n")


if __name__ == "__main__":
    main()
