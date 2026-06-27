# variables
name = "josefino"

last_name = "primero"

Last_name = "segundo"

LastName = "tercero"

#ast.name = "primero"

print()

# operadores matematicos
num1 = 10
num2 = 5
suma = num1 + num2
resta = num1 - num2
multi = num1 * num2
div = num1 / num2

# print(suma)
# print(resta)
# print(multi)
# print(div)

# print(f"El resultado de la suma es: {suma}")
# print(f"El resultado de la resta es: {resta}")
# print(f"Resultado: {multi}")
# print(f"Resultado: {div}")

# Operadores de comparacion
# Mayor que >
# menor que <
# mayor igual >=
# menor igual <=
# igual? ==
# diferente? != 

# print(num1 > num2)
# print(num1 <= num2)
# print(num1 == num2)
# print(num1 != num2)

# condicionales
# if num1 > num2:
#     print(f"{num1} es mayor que {num2}")

# if num2 > num1:
#     print(f"{num1} es mayor que {num2}")
# else:
#     print(f"{num2} es menor que {num1}")

# condicionales anidado
edad = 19
genero = "mujer"
# dia = "sabado"

# if edad >= 18:
#     if (genero == "mujer"):
#         if dia == "jueves":
#             print("Puedes pasar")
#         else:
#             print("No puedes pasar, solo jueves")
#     else:
#         print("No puedes pasar, solo mujeres")
# else:
#     print("No puedes pasar")

# operadores logicos
# if (edad > 18) and (genero == 'mujer') and ((dia == 'jueves') or (dia == 'sabado')):
#     print("Puedes pasar")
# else:
#     print("No puedes pasar")

# Condicionales encadenados, para identificar el fin de semana
#dia = input("Ingrese el dia: ")
# if dia == "viernes":
#     print("Hoy es viernes fin de semana")

# elif dia == "sabado":
#     print("Hoy es sabado fin de semana")

# elif dia == "domingo":
#     print("Hoy es domingo fin de semana")

# else:
#     print("Hoy es un dia laboral")

# Estructuras de datos
name_list = ["josefino", "primero", "segundo", "tercero"]
age_list = [10, 20, 30, 40]
weight_list = [50.5, 60.5, 70.5, 80.5]

name_list2 = [
                "josefino",
                "primero",
                "segundo",
                "tercero",
            ]


# agregando elementos a la lista
name_list.append("cuarto")

#print(name_list)

# print(name_list[0]) # josefino
# print(name_list[1]) # primero
# print(name_list[2]) # segundo
# print(name_list[3]) # tercero
# print(name_list[4]) # cuarto

# mostrar un slice de la lista
# print(name_list[1:3]) # ['josefino', 'primero', 'segundo']

# el ultimo elemento de la lista
# print(name_list[-1]) # cuarto

# cambiar el valor del primer elemento de la lista
# name_list[0] = "ruperto"
#print(name_list) # ['ruperto', 'primero', 'segundo', 'tercero', 'cuarto']

# tupla
name_tuple = (
            "josefino",
            "primero",
            "segundo",
            "tercero",
            )

# print(name_tuple[0]) # josefino

# diccionario
name_dict = {
    "name": "josefino",
    "last_name": "primero",
    "age": 30,
    "weight": 70.5,
    "favorite_foods": ["pizza", "hamburguesa", "pasta"],
    "address": {
        "street": "Calle 123",
        "city": "Lecheria",
        "country": "Pais"
    }
}

# print(name_dict["address"]['city']) # Lecheria
# print(name_dict["favorite_foods"][2]) # pasta

# bucles

# for name in name_list:
#    if name == "segundo":
#        print(f"Hola {name}")


for var in range(len(name_list)):
    print(f"Hola {name_list[var]}")

