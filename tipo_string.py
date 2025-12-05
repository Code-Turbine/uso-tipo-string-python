#**********************************************************
#Como crear un string
#**********************************************************

print('')

#Como definir un string con comillas simples
pais_europa = 'Alemania'

#Como definir un string con comillas dobles
pais_asia = "Japon"

#Como definir un string con comillas triples simples
pais_largo_america = '''El pais mas largo de america es 'Chile' '''

#Como definir un string con comillas triples dobles
pais_mas_grande_asia = """El pais mas grande de asia es "Rusia" """

print("Un pais de Europa es: ", pais_europa)
print("Un pais de asia es:", pais_asia)
print(pais_largo_america)
print(pais_mas_grande_asia)

#**********************************************************
#Inmutabilidad de los tipos de datos string
#**********************************************************
print('')
marca_computadora = "DELL"
print('La direccion de memoria a la que apunta la variable marca computadora durante su creacion es:', id(marca_computadora))

marca_computadora = "Alienware"
print('La direccion de memoria a la que apunta la variable marca computadora despues de ser modificada es:', id(marca_computadora))

#**********************************************************
#Idexacion y slicing o rebanado de un string
#**********************************************************

# nombre_variable_string[inicio:fin:paso]

# inicio: índice donde empieza (inclusivo)
# fin: índice donde termina (exclusivo, no se incluye)
# paso: cada cuántos caracteres saltar

print('')
nombre_monumento = 'Obelisco'
print('Acediendo a la primera letra de la variable "Nombre Monumento":', nombre_monumento[0]) #O
print('Acediendo a la ultima letra de la variable "Nombre Monumento":', nombre_monumento[-1]) #o
print('Acediendo a las primeras tres letras de la variable "Nombre Monumento":', nombre_monumento[0:3]) #Obe
print('Imprimiendo las letras de la variable "Nombre Monumento" en orden inverso (De la ultima a la primera):', nombre_monumento[::-1]) #ocsilebO
print('Imprimido las letras del indice 0 al 5 pero saltandoselas de dos en dos:', nombre_monumento[0:5:2]) #Oei

#**********************************************************
#Operaciones basicas que se pueden realizar con un string
#**********************************************************
print('')
nombre = 'Friedrich'
apellido = 'Wöhler'

print('Resultado de concatenar las variables nombre y apellido es:', nombre + " " + apellido) #Friedrich Wöhler
print('Resultado de repetir la variable "nombre" tres veces:', nombre * 3) #FriedrichFriedrichFriedrich
print('Resultado de buscar el caracter "r" en la variable "nombre":','r' in nombre) #True
print('Cantidad de caracteres en el string contenido en la variable "apellido":', len(apellido)) #6

#**********************************************************
#Formateo de strings
#**********************************************************
print('')
nombre_completo = 'Thomas Weber'
edad = 40

#Encrustado de variables colocando una "f" al inicio del string
print(f"Mi nombre es {nombre_completo} y tengo {edad} años")
print(f"Dentro de un año tendre {edad + 1} años")

#Encrustado de variables usando el metodo format()
print("Mi nombre es {} y tengo {} años".format( nombre_completo, edad))

#Encrustado usando el operador %
print("Mi nombre es %s" % nombre_completo)

#**********************************************************
#Caracteres de escape y raw strings
#**********************************************************

"""
\n: Significa una nueva linea
\t: Significa una tabulacion
\': Para imprimir una comilla simple dentro de un string encerrado por comillas simples
\": Para imprimir una comilla doble dentro de un string encerrado por comillas dobles
\\: Para imprimir una barra invertida
"""

print('')
print('Carlos\nGuevara') #Nos imprimira el nombre "Carlos" en una linea y el apellido "Guevara" en otra linea
print('Carlos\tGuevara ') #Nos imprimira el nombre "Carlos" y el apellido "Guevara" separados por una tabulacion
print('\'Carlos\'') #Nos imprime el nombre "Carlos" encerrado por comillas simples dentro de uns string que inicia y termina en comillas simples
print("\"Carlos\"") #Nos imprime el nombre "Carlos" encerrado por comillas dobles dentro de uns string que inicia y termina en comillas dobles
print("C:\\Usuarios\\Nombre\\Documentos") #Nos imprime la ruta de la carpeta al escapar las \
print(r"C:\Usuarios\Nombre\Documentos") #Si anteponemos la "r" a un string python ignora los caracteres de escape

#**********************************************************
#Metodos principales para trabajar con strings
#**********************************************************

"""
El método capitalize() en Python es un método de cadena incorporado que se utiliza para formatear una cadena poniendo en mayúscula su primer 
carácter y convirtiendo todos los demás caracteres a minúsculas.
"""

print('')
print('Método capitalize()')
text1 = "Hola Mundo"
capitalized_text1 = text1.capitalize()
print(capitalized_text1)

"""
El método center() en Python se usa para centrar una cadena dentro de un ancho especificado, rellenando los lados con caracteres de relleno, 
que por defecto son espacios. Este método es útil para crear salidas de texto formateadas, como títulos o tablas, y para mejorar la 
legibilidad al alinear texto visualmente. Se puede especificar el ancho total deseado y un carácter de relleno opcional. 
"""

print('')
print('Método center()')
texto = "hola"
ancho_total = 10
texto_centrado = texto.center(ancho_total)
print(f"'{texto_centrado}'")

"""
El método count() en Python se usa para contar cuántas veces aparece una subcadena (carácter o grupo de caracteres) dentro de una cadena de 
texto. Se aplica como cadena.count(subcadena) y devuelve un número entero. También se puede usar con start y end para buscar en un rango 
específico de la cadena. 
"""

print('')
print('Método count()')
texto = "banana"
conteo_a = texto.count('a')
print(f"La letra 'a' aparece {conteo_a} veces.")

"""
El método encode() en Python se usa para convertir una cadena a bytes utilizando una codificación específica, como utf-8 o ascii. Es útil 
para manejar texto internacional, para enviar datos a través de protocolos de red o para guardar texto en archivos con un formato específico. 
Se usa especificando la codificación y opcionalmente cómo manejar errores. 
"""

print('')
print('Método encode()')
# Ejemplo 1: Codificación estándar a UTF-8 (por defecto)
cadena_original = "¡Hola, mundo!"
bytes_utf8 = cadena_original.encode()
print(f"Cadena: {cadena_original}")
print(f"Bytes (UTF-8): {bytes_utf8}")

# Ejemplo 2: Codificación a ASCII con manejo de errores
cadena_con_acento = "pythön"
bytes_ascii_ignore = cadena_con_acento.encode('ascii', errors='ignore')
bytes_ascii_replace = cadena_con_acento.encode('ascii', errors='replace')
print(f"Cadena: {cadena_con_acento}")
print(f"Bytes (ASCII con ignore): {bytes_ascii_ignore}")
print(f"Bytes (ASCII con replace): {bytes_ascii_replace}")

"""
El método endswith() en Python verifica si una cadena de texto termina con un sufijo específico y devuelve True o False. Se puede usar 
para verificar si una cadena termina con un solo sufijo, con uno de varios sufijos (pasando una tupla) o dentro de un rango específico 
de la cadena utilizando los parámetros opcionales start y end. 
"""

print('')
print('Método endswith()')
texto = "Hola, bienvenido a mi mundo."
print(texto.endswith("mundo."))
# Salida: True

print(texto.endswith("hola"))
# Salida: False

"""
El método expandtabs() en Python se utiliza para reemplazar los caracteres de tabulación (\t) en una cadena por espacios, expandiendo así 
las tabulaciones. Se puede especificar el número de espacios que ocupará cada tabulación pasándolo como argumento tabsize. 
"""

print('')
print('Método expandtabs()')

cadena_con_tab = "Hola\tMundo\tPython"
cadena_expandida_default = cadena_con_tab.expandtabs()
print(f"Con tabulación por defecto: '{cadena_expandida_default}'")
# Salida: Con tabulación por defecto: 'Hola    Mundo   Python'

# Ejemplo con un tamaño de tabulación personalizado
cadena_expandida_personalizada = cadena_con_tab.expandtabs(tabsize=20)
print(f"Con tabulación de 20: '{cadena_expandida_personalizada}'")
# Salida: Con tabulación de 20: 'Hola    Mundo   Python'

"""
El método find() en Python devuelve la posición de la primera aparición de una subcadena dentro de una cadena; si no se encuentra, devuelve -1.
"""

print('')
print('Método find()')

cadena = "Hola Mundo"
posicion = cadena.find("Mundo")
print(f"La subcadena 'Mundo' está en la posición: {posicion}")
# Salida: La subcadena 'Mundo' está en la posición: 5

"""
El método format permite usar {} como marcadores de posición dentro de una cadena y luego pasar los valores al final a través de este metodo. 
"""

print('')
print('Método format()')

nombre = "Jessica"
profesion = "programadora"
origen = "músico"

plantilla = "Hola, mi nombre es {}. Soy una {} convertida de {}. Mi nombre es {}"
mensaje = plantilla.format(nombre, profesion, origen, nombre)
print(mensaje)
# Salida: Hola, mi nombre es Jessica. Soy una programadora convertida de músico. Mi nombre es Jessica.

"""
La función index() en Python devuelve el índice de la primera aparición de una subcadena dentro de una cadena. Se puede utilizar un 
índice basado en cero o un rango para buscar la subcadena. Si la subcadena no se encuentra, genera un ValueError. 
"""

print('')
print('Método index()')

texto = "¡Hola, mundo!"
indice = texto.index("mundo")
print(indice)
# Salida: 7

s1 = "banana"
indice = s1.index("an", 2, 6)
print(indice)
# Salida: 3

"""
La función isalnum() de Python verifica si todos los caracteres de una cadena son alfanuméricos (letras o números) y devuelve True si es así; 
de lo contrario, devuelve False. 
"""

print('')
print('Método isalnum()')

cadena1 = "Python123"
print(cadena1.isalnum())
# Salida: True

cadena2 = "Python 123"
print(cadena2.isalnum())
# Salida: False

"""
La función isalpha() en Python devuelve True si todos los caracteres de una cadena son alfabéticos (letras) y la cadena no está vacía; de 
lo contrario, devuelve False.
"""

print('')
print('Método isalpha()')

# Ejemplo 1: Cadena que solo contiene letras
cadena1 = "HolaMundo"
print(f"'{cadena1}'.isalpha(): {cadena1.isalpha()}")
# Salida esperada: 'HolaMundo'.isalpha(): True [1]

# Ejemplo 2: Cadena con letras y números
cadena2 = "Python3"
print(f"'{cadena2}'.isalpha(): {cadena2.isalpha()}")
# Salida esperada: 'Python3'.isalpha(): False [1]

# Ejemplo 3: Cadena con letras y espacios
cadena3 = "Hola Mundo"
print(f"'{cadena3}'.isalpha(): {cadena3.isalpha()}")
# Salida esperada: 'Hola Mundo'.isalpha(): False [1]

# Ejemplo 4: Cadena con letras y símbolos
cadena4 = "Python!"
print(f"'{cadena4}'.isalpha(): {cadena4.isalpha()}")
# Salida esperada: 'Python!'.isalpha(): False [15]

# Ejemplo 5: Cadena vacía
cadena5 = ""
print(f"'{cadena5}'.isalpha(): {cadena5.isalpha()}")
# Salida esperada: ''.isalpha(): False [1]

"""
La función isdecimal() en Python verifica si todos los caracteres de una cadena son dígitos decimales (0-9) y devuelve True si es así, 
o False en caso contrario.
"""

print('')
print('Método isdecimal()')

# Ejemplo 1: Cadena con solo dígitos
cadena1 = "12345"
print(f"'{cadena1}' es decimal: {cadena1.isdecimal()}")  # Salida: '12345' es decimal: True

# Ejemplo 2: Cadena con letras y números
cadena2 = "Hola123"
print(f"'{cadena2}' es decimal: {cadena2.isdecimal()}")  # Salida: 'Hola123' es decimal: False

# Ejemplo 3: Cadena con símbolos
cadena3 = "123$"
print(f"'{cadena3}' es decimal: {cadena3.isdecimal()}")  # Salida: '123$' es decimal: False

# Ejemplo 4: Cadena vacía
cadena4 = ""
print(f"'{cadena4}' es decimal: {cadena4.isdecimal()}")  # Salida: '' es decimal: False

# Ejemplo 5: Cadena con caracteres decimales unicode
cadena5 = "๑๒๓" #Dígitos tailandeses
print(f"'{cadena5}' es decimal: {cadena5.isdecimal()}") # Salida: '๑๒๓' es decimal: True

# Ejemplo 6: Cadena con superíndices (no son decimales)
cadena6 = "12³"
print(f"'{cadena6}' es decimal: {cadena6.isdecimal()}") # Salida: '12³' es decimal: False

"""
La función isdigit() en Python es un método de cadena que devuelve True si todos los caracteres de la cadena son dígitos (0-9) y 
False si la cadena contiene algún otro tipo de carácter, como letras o símbolos. 
"""

print('')
print('Método isdigit()')

# Ejemplo básico
cadena1 = "12345"
cadena2 = "123a"
cadena3 = "12.34"

print(f"'{cadena1}' es un dígito: {cadena1.isdigit()}")
print(f"'{cadena2}' es un dígito: {cadena2.isdigit()}")
print(f"'{cadena3}' es un dígito: {cadena3.isdigit()}")

# Ejemplo con superíndice (que isdigit() considera dígito)
cadena4 = "2²"
print(f"'{cadena4}' es un dígito: {cadena4.isdigit()}")

"""
La función str.isidentifier() en Python devuelve True si una cadena es un identificador válido y False en caso contrario.
"""

print('')
print('Método isidentifier()')

# Identificador válido
cadena1 = "mi_variable"
print(f"'{cadena1}' es un identificador válido: {cadena1.isidentifier()}")
# Salida: 'mi_variable' es un identificador válido: True

# Identificador inválido (empieza con un número)
cadena2 = "123variable"
print(f"'{cadena2}' es un identificador válido: {cadena2.isidentifier()}")
# Salida: '123variable' es un identificador válido: False

# Identificador inválido (contiene espacios)
cadena3 = "mi variable"
print(f"'{cadena3}' es un identificador válido: {cadena3.isidentifier()}")
# Salida: 'mi variable' es un identificador válido: False

# Identificador inválido (contiene un guion)
cadena4 = "mi-variable"
print(f"'{cadena4}' es un identificador válido: {cadena4.isidentifier()}")
# Salida: 'mi-variable' es un identificador válido: False

# Palabra clave reservada (inválido como identificador)
cadena5 = "if"
print(f"'{cadena5}' es un identificador válido: {cadena5.isidentifier()}")
# Salida: 'if' es un identificador válido: False

# Identificador válido (con guion bajo inicial)
cadena6 = "_variable_con_guion"
print(f"'{cadena6}' es un identificador válido: {cadena6.isidentifier()}")
# Salida: '_variable_con_guion' es un identificador válido: True

# Identificador válido (alfanumérico y con números)
cadena7 = "variable123"
print(f"'{cadena7}' es un identificador válido: {cadena7.isidentifier()}")
# Salida: 'variable123' es un identificador válido: True

"""
La función islower() en Python comprueba si todos los caracteres alfabéticos en una cadena están en minúsculas y devuelve True, de lo 
contrario devuelve False.
"""

print('')
print('Método islower()')

cadena1 = "hola mundo"
cadena2 = "Hola Mundo"
cadena3 = "hola mundo 123"
cadena4 = "12345"
cadena5 = "¡hola!"

print(f"'{cadena1}'.islower(): {cadena1.islower()}")  # Salida: True
print(f"'{cadena2}'.islower(): {cadena2.islower()}")  # Salida: False
print(f"'{cadena3}'.islower(): {cadena3.islower()}")  # Salida: True
print(f"'{cadena4}'.islower(): {cadena4.islower()}")  # Salida: False (no hay caracteres alfabéticos)
print(f"'{cadena5}'.islower(): {cadena5.islower()}")  # Salida: True

"""
La función isnumeric() en Python se utiliza para verificar si todos los caracteres de una cadena son numéricos y devuelve True si lo son, 
de lo contrario, devuelve False.
"""

print('')
print('Método isnumeric()')

cadena1 = "12345"
cadena2 = "Hola123"
cadena3 = "10km2"

print(f"'{cadena1}' es numérico: {cadena1.isnumeric()}")  # Salida: True
print(f"'{cadena2}' es numérico: {cadena2.isnumeric()}")  # Salida: False
print(f"'{cadena3}' es numérico: {cadena3.isnumeric()}")  # Salida: False

"""
El método isprintable() en Python verifica si todos los caracteres de una cadena son imprimibles. Devuelve True si todos los caracteres 
son imprimibles (letras, números, símbolos y espacios), y False si la cadena contiene al menos un carácter no imprimible como \n 
(salto de línea) o \t (tabulación). 
"""

print('')
print('Método isprintable()')

cadena1 = "Hola Mundo 123"
cadena2 = "Hola\n Mundo"
cadena3 = "Otro texto con símbolos $@!"

print(f"'{cadena1}' es imprimible: {cadena1.isprintable()}")
print(f"'{cadena2}' es imprimible: {cadena2.isprintable()}")
print(f"'{cadena3}' es imprimible: {cadena3.isprintable()}")

"""
El método isspace() en Python verifica si todos los caracteres de una cadena son espacios en blanco (como espacios, tabulaciones 
\t y saltos de línea \n).
"""

print('')
print('Método isspace()')

frase = "  Hola   mundo\n "

# Dividir la frase en palabras
palabras = frase.split()

for palabra in palabras:
    if palabra.isspace():
        print(f"'{palabra}' contiene solo espacios.")
    else:
        print(f"'{palabra}' no contiene solo espacios.")

# Resultado:
# 'Hola' no contiene solo espacios.
# 'mundo' no contiene solo espacios.

"""
La función istitle() en Python se utiliza para verificar si una cadena de texto tiene formato de título, es decir, si cada 
palabra comienza con una mayúscula y el resto de las letras son minúsculas.
"""

print('')
print('Método istitle()')

# Ejemplo con una cadena en formato de título
cadena1 = "Esta Es Una Cadena De Título"
print(f"'{cadena1}'.istitle() es: {cadena1.istitle()}")

# Ejemplo con una cadena que no está en formato de título (todas en mayúsculas)
cadena2 = "ESTA NO ES UNA CADENA DE TÍTULO"
print(f"'{cadena2}'.istitle() es: {cadena2.istitle()}")

# Ejemplo con una cadena que no está en formato de título (letras en minúscula)
cadena3 = "esta es una cadena de título"
print(f"'{cadena3}'.istitle() es: {cadena3.istitle()}")

# Ejemplo con una cadena vacía
cadena4 = ""
print(f"'{cadena4}'.istitle() es: {cadena4.istitle()}")

"""
La función str.isupper() de Python se usa para verificar si todos los caracteres alfabéticos de una cadena están en mayúsculas, 
devolviendo True si es así y False en caso contrario. No tiene parámetros y se llama directamente sobre la variable de cadena. 
"""

print('')
print('Método isupper()')

# Cadena 1: Todos los caracteres son mayúsculas
cadena1 = "HOLA"
print(f"'{cadena1}' está en mayúsculas: {cadena1.isupper()}")

# Cadena 2: Mezcla de mayúsculas y minúsculas
cadena2 = "Hola"
print(f"'{cadena2}' está en mayúsculas: {cadena2.isupper()}")

# Cadena 3: Contiene números y espacios (solo se consideran letras)
cadena3 = "HOLA MUNDO 123"
print(f"'{cadena3}' está en mayúsculas: {cadena3.isupper()}")

# Cadena 4: Contiene símbolos
cadena4 = "¡HOLA!"
print(f"'{cadena4}' está en mayúsculas: {cadena4.isupper()}")

"""
La función join() en Python combina los elementos de una lista u otro iterable en una sola cadena, utilizando el string en el que se 
llama como separador.
"""

print('')
print('Método join()')

# Ejemplo con una lista de strings
frutas = ["manzana", "banana", "cereza"]
separador = " y "
frase_frutas = separador.join(frutas)
print(frase_frutas)
# Output: manzana y banana y cereza

"""
La función str.ljust() de Python justifica una cadena a la izquierda, rellenándola hasta un ancho específico con un carácter 
determinado (espacios por defecto). Se utiliza para alinear texto en tablas, rellenando el espacio restante con 
el carácter especificado. 
"""

print('')
print('Método ljust()')

def imprimir_tabla(datos, encabezados):
    # Determina la longitud máxima de los encabezados
    max_len = max(len(str(h)) for h in encabezados)

    # Imprime los encabezados justificados
    encabezados_formateados = " | ".join(h.ljust(max_len) for h in encabezados)
    print(encabezados_formateados)

    # Imprime una línea separadora
    print("-" * len(encabezados_formateados))

    # Imprime las filas de datos justificadas
    for fila in datos:
        fila_formateada = " | ".join(str(d).ljust(max_len) for d in fila)
        print(fila_formateada)

# Datos de ejemplo
encabezados_ejemplo = ["Nombre", "Edad"]
datos_ejemplo = [
    ["Juan", 30],
    ["María", 25],
    ["Pedro", 35]
]

imprimir_tabla(datos_ejemplo, encabezados_ejemplo)

"""
La función lower() en Python convierte todos los caracteres de una cadena a minúsculas, dejando los números y caracteres 
especiales sin cambios.
"""

print('')
print('Método lower()')

nombre_min = "JUAN"
print(nombre_min.lower())

"""
La función str.maketrans() en Python crea una tabla de traducción que se usa con el método translate() para reemplazar o eliminar 
caracteres en una cadena. El uso más común es con dos cadenas (una para los caracteres a reemplazar y otra para los reemplazos) 
o con un diccionario. 
"""

print('')
print('Método maketrans()')

# Cadenas de entrada para el mapeo
intab = "aeiou"
outtab = "12345"

# Crea la tabla de traducción
translation_table = str.maketrans(intab, outtab)

# Cadena de texto original
original_string = "hello world"

# Traduce la cadena
translated_string = original_string.translate(translation_table)

print(translated_string)

"""
El método partition() de una cadena en Python divide la cadena en tres partes basándose en el primer separador que encuentra: 
la parte antes del separador, el separador mismo y la parte después del separador. 
"""

print('')
print('Método partition()')

cadena_ejemplo = "hola mundo y texto adicional"
separador = "mundo"

partes = cadena_ejemplo.partition(separador)

print(partes)
# Salida: ('hola ', 'mundo', ' y texto adicional')

"""
La función replace() en Python se utiliza para reemplazar subcadenas dentro de una cadena, mientras que un "tabla" en este contexto 
generalmente se refiere a una tabla de reemplazos o un diccionario de reemplazos.
"""

print('')
print('Método replace()')

s = "hola mundo"
reemplazos = {'h': 'H', 'o': '0', 'd': 'D'}

# Aplicar los reemplazos uno por uno
for caracter_original, caracter_nuevo in reemplazos.items():
    s = s.replace(caracter_original, caracter_nuevo)

print(s) # Salida: "Hell0 w0rLD"

"""
La función split() en Python divide una cadena en una lista de subcadenas usando un delimitador específico. 
"""

print('')
print('Método split()')

mi_cadena = "Python es genial"
palabras = mi_cadena.split()
print(palabras) 
# Salida: ['Python', 'es', 'genial']

"""
El método splitlines() en Python divide una cadena en una lista de líneas, usando caracteres de salto de línea como separadores.
"""

print('')
print('Método splitlines()')

# Ejemplo básico
texto_multilinea = "Esta es la primera línea.\nEsta es la segunda línea.\nEsta es la tercera."
lista_de_lineas = texto_multilinea.splitlines()
print(lista_de_lineas)
# Salida: ['Esta es la primera línea.', 'Esta es la segunda línea.', 'Esta es la tercera.']

"""
La función startswith() en Python verifica si una cadena comienza con un prefijo específico, devolviendo True o False. 
"""

print('')
print('Método startswith()')

texto = "Hola Mundo"
prefijo = "Hola"
print(texto.startswith(prefijo))

texto = "Hola Mundo"
prefijo = "Adiós"
print(texto.startswith(prefijo))

"""
La función strip() en Python se utiliza para eliminar caracteres no deseados del principio y del final de una cadena. 
"""

print('')
print('Método strip()')

cadena_con_espacios = "   Hola Mundo   "
cadena_limpia = cadena_con_espacios.strip()
print(cadena_limpia)

cadena_con_saltos = "\n\t Texto con saltos \t\n"
cadena_limpia_saltos = cadena_con_saltos.strip()
print(cadena_limpia_saltos)

"""
La función swapcase() de Python es un método de cadena que intercambia mayúsculas por minúsculas y viceversa en una cadena de texto, 
dejando intactos los caracteres no alfabéticos como números o símbolos. 
"""

print('')
print('Método swapcase()')

# Ejemplo 1: Cadena con mayúsculas y minúsculas mixtas
texto_original = "Hola Mundo 123"
texto_invertido = texto_original.swapcase()
print(texto_invertido) 
# Resultado: hOLA mUNDO 123

# Ejemplo 2: Cadena con solo minúsculas
minusc = "este texto está en minúsculas"
invertido_minusc = minusc.swapcase()
print(invertido_minusc)
# Resultado: ESTE TEXTO ESTÁ EN MINÚSCULAS

# Ejemplo 3: Cadena con solo mayúsculas
mayusc = "ESTE TEXTO ESTÁ EN MAYÚSCULAS"
invertido_mayusc = mayusc.swapcase()
print(invertido_mayusc)
# Resultado: este texto está en minúsculas

"""
El método title() en Python convierte la primera letra de cada palabra en una cadena a mayúscula, mientras que el resto de las 
letras de cada palabra se vuelven minúsculas. 
"""

print('')
print('Método title()')

# Cadena original
texto_original = "hola mundo python"

# Usando el método title() directamente
texto_titulo = texto_original.title()
print(f"Con método directo: {texto_titulo}")

# Usando el método title() dentro de una f-string
autor = "gabriel garcia"
print(f"Usando f-string: {autor.title()}")

# Ejemplo con apóstrofe
ejemplo_apostrofe = "un libro de g. garcia"
print(f"Con apóstrofe: {ejemplo_apostrofe.title()}")

"""
La función str.translate() de Python se usa para reemplazar o eliminar caracteres en una cadena. Se utiliza junto con 
str.maketrans() para crear una tabla de traducción que mapea caracteres de un conjunto a otro.
"""

print('')
print('Método translate()')

# 1. Crear una tabla de traducción
# maketrans() crea una tabla de mapeo de 'aeiou' a '12345'
tabla_traduccion = str.maketrans('aeiou', '12345')

# 2. La cadena original
cadena_original = "this is a string example"

# 3. Usar translate() con la tabla para traducir la cadena
cadena_traducida = cadena_original.translate(tabla_traduccion)

# 4. Imprimir el resultado
print(cadena_traducida)

"""
La función upper() en Python convierte una cadena a mayúsculas, creando una nueva cadena sin modificar la original. 
"""

print('')
print('Método upper()')

mi_cadena = "ejemplo en minúsculas"
cadena_mayusculas = mi_cadena.upper()

print(cadena_mayusculas)
# Salida: EJEMPLO EN MINÚSCULAS

otra_cadena = "Python 3.10"
otra_cadena_mayusculas = otra_cadena.upper()

print(otra_cadena_mayusculas)
# Salida: PYTHON 3.10

"""
La función zfill() de Python se utiliza para rellenar una cadena con ceros a la izquierda hasta que alcance una longitud específica.
"""

print('')
print('Método zfill()')

# Ejemplo 1: Rellenar un número
numero = "42"
numero_formateado = numero.zfill(5)
print(numero_formateado)
# Salida: 00042

# Ejemplo 2: Rellenar una palabra
cadena = "Python"
cadena_formateada = cadena.zfill(10)
print(cadena_formateada)
# Salida: 0000Python

# Ejemplo 3: Rellenar un número negativo
numero_negativo = "-7"
numero_formateado_negativo = numero_negativo.zfill(6)
print(numero_formateado_negativo)
# Salida: -00007

# Ejemplo 4: Si la longitud especificada es menor
cadena_corta = "123"
resultado_corto = cadena_corta.zfill(2)
print(resultado_corto)
# Salida: 123
