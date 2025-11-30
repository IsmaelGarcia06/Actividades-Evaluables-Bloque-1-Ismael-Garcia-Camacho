"""
Este programa recorre una lista de nombres y muestra aquellos que no comienzan
con la letra "A", sin importar si está en mayúscula o minúscula. Se utiliza la
sentencia 'continue' para saltar los nombres que comienzan con dicha letra.
"""

nombres = ["Ana", "Juan", "andrés", "María", "Alberto", "Sofía", "antonio"]

for nombre in nombres:

    if nombre.startswith("A") or nombre.startswith("a"):
        continue


    print(nombre)
