"""
Open a file
search a word
return true or false

INPUT   
archivo
palabra

PROCESO
abrir archivo
separar palabras
comparar
contar aparición
imprimir linea

OUTPUT
cuantas veces aparece palabra
linea con la palabra


¿Cómo puedo hacer que el bash siga mostrandose como una pantalla con opciones hasta que 
lo cierre? Seguir buscando en el mismo archivo sin tener que pasarlo cada vez
"""
import sys
import argparse


def search_2():
    with open(document, "r", encoding="utf-8") as file:
        count = 0
        lines = []
        for line in file:
            line_words = line.split()
            for word in line_words:
                if key == word.lower():
                    count = count + 1
                    lines.append(line.strip())
    print(f"This word appears {count} times in this document\n" )
    for l in lines:
        print(l)

parser = argparse.ArgumentParser(description = "Searching your word")

subparsers = parser.add_subparsers(dest="command", help="Avaiable subcommands")
subparsers.add_parser("search")

args = parser.parse_args()

if args.command == "search":
    document = input("Write here the destination of the file you want to work with: ").strip('"')
    key = input("Write now the word you want to search: ")
    search_2()
else:
    parser.print_help()