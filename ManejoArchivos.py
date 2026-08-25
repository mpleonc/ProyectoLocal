from io import open

#archivo_texto=open("archivo.txt","w")
#frase="Es un estupendo dia para estudiar Python \n el miercoles"
#archivo_texto.write(frase)
#archivo_texto.close()

#archivo_texto=open("archivo.txt","r")
#texto= archivo_texto.read()
#archivo_texto.close()
#print(texto)

#archivo_texto=open("archivo.txt","r")
#lineas_texto= archivo_texto.readlines()
#archivo_texto.close()
#print(lineas_texto)

#archivo_texto= open("archivo.txt", "a")
#archivo_texto.write("\n siempre es una buena ocasion para estudiar python")
#archivo_texto.close()

#archivo_texto=open("archivo.txt","r")
#archivo_texto.seek(0)
#print(archivo_texto.read(11))
#print(archivo_texto.read())

#archivo_texto=open("archivo.txt", "r")
#archivo_texto.seek(len(archivo_texto.read())/2)
#print(archivo_texto.read())

#archivo_texto.seek(len(archivo_texto.readline()))
#print(archivo_texto.read())


archivo_texto=open("archivo.txt", "r+") #lectura y escritura
#archivo_texto.write("Comienzo del texto")
#print(archivo_texto.read())
#print(archivo_texto.readlines())
#lista_texto= archivo_texto.readlines()
#lista_texto[1]="Esta linea ha sido incluida desde el exterior \n"
#lista_texto.append("\n agrego una ultima linea...")
#archivo_texto.seek(0)
#archivo_texto.writelines(lista_texto)
print(archivo_texto.readlines())
archivo_texto.close




