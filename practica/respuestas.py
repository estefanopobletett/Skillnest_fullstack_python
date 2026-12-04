
#1

# Mensaje inicial
nombre = "Alex"
print("Hola", nombre)

#2

if 8 > 3:
    pass  #no muestra error

#3
edad = 18
if edad == 18:
    print("numero igual a 18")
else:
    print("el numero no es igual a 18")


#4
a = 8
b = 2.5
c = "8"
d = True
e = complex(3)

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))

#5

import random
n = random.randint(5, 10)
dia = random.choice(["lunes", "viernes"])

print(dia)
print(n)



#6

for n in range(1, 4):
    print(n)


#7

nota = float(input("Nota: "))
print(nota)

#8

print(int(7.9), float(3), type("5"))

#9

nombre = "Sol"
edad = 16

print(f"Hola {nombre} {edad}"); print("Hola {} {}".format(nombre, edad)); print("Hola %s %d" % (nombre, edad))

#10

texto = "PYTHON web"
print(texto.lower().replace("web", "3").upper())    

#11

palabra = "banana"
print(palabra.count("a"), palabra.find("na"), palabra[0])

#12

print("A12".isalnum(), "ABC".isalpha(), "123".isdigit(), "ABC".islower(), "ABC".isupper())

#13

datos = [4, 8, 12]
datos[1] = 10
datos.append(20)
datos.pop(0)

print(datos)


#14

matriz = [[2, 4, 6], [7, 8, 9]]


print(matriz[1][2])

#15

a = [1, 2] * 2 + [3]
print(a[1:4])


#16
t = (2, 4)

t = t + (6,)

print(t)

#17

p = {"nombre": "Sol", "edad": 16}
print("edad" in p, p.get("curso", "Sin curso"), len(p))

#18

#.items()

#19

a = {"x": 1}
b = a.copy()
b.update({"x": 2})
a.clear()
print(len(a), b["x"])


#20

edad = 18 
inscrito = False

print(edad >= 18 and not inscrito)


#21

nota1 = float(input("Primera nota: "))
nota2 = float(input("Segunda nota: "))
promedio = (nota1 + nota2) / 2
if promedio >= 6:
    print("Sobresaliente")
elif promedio >= 4:
    print(f"Aprobado: {promedio}")
else:
    print("Reprobado")



#22

archivo = "Informe FINAL.PY".lower()
partes = archivo.split(" ")
nombre = "_".join(partes)
if nombre.endswith(".py"):
    print(nombre)
else:
    print("Inválido")

#23

nombres = ["Ana", "Luis", "Eva"]
nombres.reverse()
if nombres.index("Ana") == 2:
    print(nombres[0])
else:
    print("Ana")


#24

t = (9, 3, 6)
a = [9, 3, 6]
b = sorted(a)
a.sort(reverse=True)
if sum(t) == 18 and max(t) - min(t) == 6:
    print(b[0], a[0], t[:2])
else:
    print("Error")

#25

codigo = "AB12"
if len(codigo) == 4 and codigo.isalnum() and not codigo.isalpha():
    print("Válido")
elif codigo.isdigit() or codigo.islower():
    print("Revisar")
else:
    print("Inválido")



    #26

usuarios = {"u1": {"edad": 18, "cursos": ["Python", "Web"]}}
u = usuarios["u1"]
if u["edad"] >= 18 and "Python" in u["cursos"]:
    print(u["cursos"][1])
else:
    print("Sin acceso")

#27

stock = {"a": 2, "b": 4, "c": 1}
x = stock.pop("b")
del stock["c"]
if "b" not in stock and x == 4:
    print(len(stock))
else:
    print(0)


#28

n = 25
if n > 10:
    print("A")
if n > 20:
    print("B")
elif n > 5:
    print("C")
else:
    print("D")


#29

edad = 18
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")

#30

codigo = "PY2026"
if codigo == "PY2026":
    print("Correcto")
else:
    print("Incorrecto")

#31

nota = float(input("Nota: "))
if nota >= 4.0:
    print("Aprobado")
else:
    print("Reprobado")

#32

niveles = ("básico", "medio")
niveles = niveles + ("avanzado",)
if niveles[2] == "avanzado":
    print(niveles[2])

#33

cantidad = 3
if cantidad > 0:
    print(f'''productos: {cantidad}''')
else:
    print("Sin productos")

#34

a = float(input("Nota 1: "))
b = float(input("Nota 2: "))

notas = []
notas.append(a)
notas.append(b)

prom = (notas[0] + notas[1]) / len(notas)

if prom >= 4:
    print("Aprobado")
else:
    print("Reprobado")


#35

archivo = input("Archivo: ").lower()
if archivo.endswith(".py") and len(archivo) > 3:
    print("Archivo Python")
else:
    print("Archivo inválido")


#36

tienda = {"productos": ["pan", "leche", "arroz"]}
p = input("Producto: ").lower()
productos = tienda["productos"]
if p in productos:
    pos = productos.index(p)
    print(f"Posición: {pos}")
else:
    print("No disponible")


#37

stock = {"pan": 5, "leche": 3}
p = input("Producto: ").lower()
c = input("Cantidad a agregar: ")
if p in stock and c.isdigit():
    cantidad = int(c)
    actual = stock.get(p)
    stock.update({p: actual + cantidad})
    print(stock[p])
else:
    print("Dato inválido")





# 38. Desafío 1 — Sistema de clasificación académica
# *
# Soliciten el nombre y tres notas decimales. 
# Guarden las notas en una lista. Si alguna está fuera de 1.0 a 7.0 inclusive,
#  informen que los datos no son válidos y no calculen resultados.
#  Si son válidas, calculen el promedio, la nota mayor y la menor.
#  Clasifiquen el promedio sin redondearlo previamente:
#  sobresaliente desde 6.0;
#  aprobado  desde 4.0 hasta menos de 6.0;
#  reprobado por debajo de 4.0. 
# Muestren nombre,
#  promedio con dos decimales, mayor, menor y clasificación con f-strings.

# Supongan entradas numéricas decimales ordinarias (no infinitos ni NaN).
# Ejemplo: Sol, 5.0, 6.0, 7.0 → Promedio 6.00; mayor 7.0; menor 5.0; Sobresaliente.
# Prueben también 4.0, 4.0, 4.0 y 0.9, 5.0, 6.0.

nombre = input("ingrese el nombre: ")
n1 = float(input("ingrese la primera nota: "))
n2 = float(input("ingrese la segunda nota: "))
n3 = float(input("ingrese la tercera nota: "))

notas = [n1, n2, n3]

if (n1 < 1.0 or n1 > 7.0) or (n2 < 1.0 or n2 > 7.0) or (n3 < 1.0 or n3 > 7.0):
    print("Los datos no son válidos")
else:
    promedio = n1 + n2 + n3 / 3
    mayor = max(notas)
    menor = min(notas)
    
    if promedio >= 6.0:
        clasificacion = "Sobresaliente"
    elif promedio >= 4.0:
        clasificacion = "Aprobado"
    else:
        clasificacion = "Reprobado"
        
    print(f"Nombre: {nombre}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Nota mayor: {mayor}")
    print(f"Nota menor: {menor}")
    print(f"Clasificación: {clasificacion}")



# 39. Desafío 2 — Sistema de compra y descuentos
# *
# Creen el catálogo {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000} en pesos chilenos.
#  Soliciten nombre del cliente, producto y cantidad.
#  Usen lower() para normalizar el producto y al menos otro método de strings para
#  el nombre o la cantidad. Verifiquen que el producto exista y que la cantidad sea un entero positivo.
#  Supongan que se ingresan cantidades en formato entero (pueden ser negativas). Si los datos son válidos
#  calculen subtotal y descuento: desde $30.000, 15%; desde $15.000 y menos de $30.000, 10%; por debajo de $15.000, 0%. Muestren cliente,
#  producto, cantidad, subtotal, descuento en pesos y total.
#  Si hay un error, informen el motivo y no calculen la venta.

# Ejemplo: Sol, MOCHILA, 2 → subtotal $30.000; descuento $4.500; total $25.500.
# Prueben mochila x1, cuaderno x2 y un producto inexistente.


catalogo = {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000}

cliente = input("Ingrese el nombre del cliente: ").strip().title()
producto = input("Ingrese el producto: ").strip().lower()
cantidad = int(input("Ingrese la cantidad: "))

if producto not in catalogo:
    print("Error: El producto no existe en el catálogo.")
elif cantidad <= 0:
    print("Error: La cantidad debe ser un número entero positivo.")
else:
    precio = catalogo[producto]
    subtotal = precio * cantidad
    
    if subtotal >= 30000:
        porcentaje = 0.15
    elif subtotal >= 15000:
        porcentaje = 0.10
    else:
        porcentaje = 0
        
    descuento = int(subtotal * porcentaje)
    total = subtotal - descuento
    
    print(f"Cliente: {cliente}")
    print(f"Producto: {producto}")
    print(f"Cantidad: {cantidad}")
    print(f"Subtotal: ${subtotal}")
    print(f"Descuento: ${descuento}")
    print(f"Total: ${total}")



# 40. Desafío 3 — Acceso a evento tecnológico
# *
# Soliciten nombre ficticio, edad entera, categoría, inscripción (si/no, sin tilde) y código.
#  Normalicen categoría e inscripción con lower().
#  Almacenen los datos en un diccionario y definan una tupla con las categorías permitidas:
#  estudiante y expositor.
#  Supongan que el código contiene únicamente caracteres ASCII.
#  El código debe tener exactamente seis caracteres alfanuméricos,
#  e iniciar con dos letras "LV" mayúsculas (pueden usar slicing).
#  El acceso requiere edad entre 15 y 99 inclusive, categoría permitida,
#  inscripción "si" y código válido. Si hay varios problemas,
#  informen el primero según este orden: edad, categoría,
#  inscripción ("no" o valor distinto de "si"), código.
#  Si todo se cumple muestren acceso autorizado y el nombre.
#  Utilicen if/elif/else y operadores lógicos.

# Supongan que la edad ingresada es un entero.
# Ejemplo: Sol, 15, ESTUDIANTE, SI, LV1234 → Acceso autorizado: Sol.
# Prueben una edad de 14, categoría visitante y código LV12-4.


nombre = input("Ingrese nombre ficticio: ")
edad = int(input("Ingrese edad: "))
categoria = input("Ingrese categoría: ").lower()
inscripcion = input("Ingrese inscripción (si/no): ").lower()
codigo = input("Ingrese código: ")

datos = {
    "nombre": nombre,
    "edad": edad,
    "categoria": categoria,
    "inscripcion": inscripcion,
    "codigo": codigo
}

categorias_permitidas = ("estudiante", "expositor")

if datos["edad"] < 15 or datos["edad"] > 99:
    print("Error: La edad debe estar entre 15 y 99 años.")
elif datos["categoria"] not in categorias_permitidas:
    print("Error: Categoría no permitida.")
elif datos["inscripcion"] != "si":
    print("Error: Inscripción no válida.")
elif len(datos["codigo"]) != 6 or not datos["codigo"].isalnum() or datos["codigo"][:2] != "LV":
    print("Error: Código no válido.")
else:
    print(f"Acceso autorizado: {datos['nombre']}")