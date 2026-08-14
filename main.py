import Operaciones


def main():
    try:
        numero1 = float(input("Ingrese el primer número: "))
        numero2 = float(input("Ingrese el segundo número: "))
    except ValueError:
        print("Error: debe ingresar valores numéricos.")
        return

    operacion = input(
        "Ingrese la operación (suma, resta, multiplicación o división): "
    ).strip().lower()

    try:
        if operacion in ("suma", "sumar", "+"):
            resultado = Operaciones.sumar(numero1, numero2)
        elif operacion in ("resta", "restar", "-"):
            resultado = Operaciones.restar(numero1, numero2)
        elif operacion in ("multiplicación", "multiplicacion", "multiplicar", "*"):
            resultado = Operaciones.multiplicar(numero1, numero2)
        elif operacion in ("división", "division", "dividir", "/"):
            resultado = Operaciones.dividir(numero1, numero2)
        else:
            print("Error: operación no válida.")
            return

        print(f"El resultado es: {resultado}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
