# Cifrado César - Taller 1 SI3006 Ciberseguridad

Script en **Python 3** que permite **cifrar y descifrar** información utilizando el método criptográfico **César**, permitiendo al usuario escoger la **llave numérica** (el desplazamiento) para cifrar la información.

Universidad EAFIT — SI3006 Ciberseguridad — 2026-2

## 📂 Contenido del repositorio

| Archivo | Descripción |
|---|---|
| `cesar.py` | Programa principal con menú interactivo para cifrar/descifrar texto. |
| `test_cesar.py` | Script de pruebas automatizadas (5 casos de prueba) que evidencian el correcto funcionamiento del cifrado y descifrado. |
| `evidencia_pruebas.txt` | Salida en consola de las 5 pruebas ejecutadas (evidencia del punto 4.b del taller). |
| `demo_interactivo.txt` | Evidencia adicional del uso del programa en modo interactivo (menú). |

## ⚙️ ¿Cómo funciona?

El cifrado César desplaza cada letra del alfabeto un número fijo de posiciones (la **llave**). Por ejemplo, con llave = 3: `A → D`, `B → E`, `C → F`, etc.

- Se preservan mayúsculas y minúsculas.
- Los caracteres no alfabéticos (números, espacios, símbolos, tildes/ñ) **no se modifican**.
- Se admite cualquier llave entera (positiva, negativa, o mayor a 26); internamente se normaliza con módulo 26.
- Descifrar es equivalente a cifrar con la llave negativa (`-llave`).

## ▶️ Uso

### Modo interactivo (menú)

```bash
python3 cesar.py
```

Esto despliega un menú con las opciones:
1. Cifrar texto
2. Descifrar texto
3. Salir

### Uso como módulo / desde otro script

```python
from cesar import cesar_cifrar, cesar_descifrar

cifrado = cesar_cifrar("Hola Mundo", 4)      # -> "Lspe Qyrhs"
original = cesar_descifrar(cifrado, 4)        # -> "Hola Mundo"
```

## 🧪 Ejecutar las pruebas (evidencia)

```bash
python3 test_cesar.py
```

Este script ejecuta **5 pruebas** distintas:
1. Cifrado con llave positiva pequeña (llave = 3).
2. Cifrado con llave mayor a 26 (llave = 29, equivalente a 3 mod 26).
3. Cifrado con llave negativa (llave = -5).
4. Cifrado de texto con números, símbolos y ñ (no deben alterarse).
5. Descifrado directo de un mensaje ya cifrado (llave = 10).

Cada prueba de cifrado además verifica automáticamente que, al descifrar el resultado con la misma llave, se recupera el texto original exacto (round-trip test).

## 👤 Autor

Andrés David Echeverri Barrientos, Samuel Molina Echeverri, David Felipe Rios, Maria Antonia Muñoz, Isabella Bejarano, Juan Carlos Fernández Vanoy — SI3006 Ciberseguridad — Universidad EAFIT
