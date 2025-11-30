"""Escribir un programa que pida al usuario tres notas de un alumno y calcule su promedio
y esta mal por que hara antes la division que la suma y se arregla poniendole parentesis"""
nota1 = input("ingrese la primera nota: ")
nota2 = input("ingrese la segunda nota: ")
nota3 = input("ingrese la tercera nota: ")
promedio = float(nota1) + float(nota2) + float(nota3) / 3
