# Paso 1 "Buscar el valor actual o definir el valor actual del Euro y Dolar con respecto al peso mexicano"

Tipo_cambio_eur_a_Mxn = 23.70 
Tipo_cambio_usd_a_Mxn = 20.75 

# Paso 2 "Solicitar al usuario el tipo de conversión (Euro a Mx) o (Dolar a Mx)"

tipo_conversion = input("ingrese la moneda de origen para la conversión (EUR/USD): ")

# Paso 3 "Solicitar al usuario el monto a convertir"


monto_a_convertir = float(input("Ingrese el monto a convertir: "))


 # Paso 4 "Realizar la conversión utilizando el tipo de cambio correspondiente"

if tipo_conversion.upper () == "EUR":
    resultado = monto_a_convertir * Tipo_cambio_eur_a_Mxn
    print("El resultado de la conversión de EUR a MXN es;", resultado)
elif tipo_conversion.upper () == "USD":
    resultado = monto_a_convertir * Tipo_cambio_usd_a_Mxn
    print("El resultado de la conversión de USD a MXN es:",resultado)
else:
    print("No está disponible este tipo de conversión actualmente")


