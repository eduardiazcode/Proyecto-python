print("Hola mundo")

# Variables:

# Es un contenedor para almacenar valores de datos.
# Este contenedor va tener un nombre.
# Es creada la primera vez que se le asigna un valor

x = 5
X = 6 # caseSensitive (interpreta como distinto una mayuscula de una minuscula)
txt = "Esto es un texto"

print(x)
print(txt)

# NOMBRES ADMITIDOS POR VARIABLES

# Puede empezar con una letra o un guion bajo (underscore)

mivariable = "texto"
_mivariable = "Otro texto"
MIOTRAVARIABLE = """
Otro texto más
"""
_Miotravariablemás = '''
otro texto más con comillas simples triples
'''

print(mivariable)
print(_mivariable)
print(MIOTRAVARIABLE)
print(_Miotravariablemás)

# Una variable no puede empezar con un número

# Solo pueden contener caracteres alfanumericos y guiones bajo (a-z 0-9 _)
mivariable123 = "texto"
_123mivariable = "texto"

# No se puede usar palabras reservadas de Python
# and = "american"
# True = "american"
