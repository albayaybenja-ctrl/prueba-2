
# Ejercicio 1
# Cálculo de medicamentos y despacho

# Valores base
VALOR_MEDICAMENTOS = 60000
VALOR_DESPACHO = 8000

# Entrada de datos
edad = int(input("Ingrese su edad: "))
tramo = input("Ingrese su tramo (A, B, C o D): ").upper()


# Cálculo descuento medicamentos


descuento_medicamentos = 0

if edad <= 30:

    if tramo == "A" or tramo == "B":
        descuento_medicamentos = 0.18
    elif tramo == "C" or tramo == "D":
        descuento_medicamentos = 0.12

elif 31 <= edad <= 60:

    if tramo == "A" or tramo == "B":
        descuento_medicamentos = 0.12
    elif tramo == "C" or tramo == "D":
        descuento_medicamentos = 0.08

# Si edad > 60, descuento = 0%

# Valor final medicamentos
valor_final_medicamentos = VALOR_MEDICAMENTOS * (1 - descuento_medicamentos)


# Cálculo descuento despacho


descuento_despacho = 0

if tramo == "A" or tramo == "B":
    descuento_despacho += 0.10

    if edad >= 55:
        descuento_despacho += 0.05

# Valor final despacho
valor_final_despacho = VALOR_DESPACHO * (1 - descuento_despacho)


# Resultados


print("\nRESULTADOS")
print("El valor de medicamentos es:", int(valor_final_medicamentos))
print("El valor del despacho es:", int(valor_final_despacho))