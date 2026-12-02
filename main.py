import click #librería para crear interfaces de línea de comandos

from pathlib import Path 
from shutil import rmtree  # Librería nativa de Python, sirve para borrar una carpeta y todo lo que contiene.
from clasificacion_cliente import agrupar_clientes  # Importa la función de clasificación de clientes.
from clasificacion_MRN import agrupar_MRN  # Importa la función de clasificación de MRNs.
from clasificacion_tipo import nombre_tipo  # Importa la función de clasificación por tipos.
from informe import generar_informe  # Importa la función de generación de informes.


@click.group() #Crear grupo de comandos
def main():
    pass 

@main.command() #Crear comando 
def saluda_usuarios():
    print("¡Hola, usuarios!")


@main.command("clientes")  # Registra el comando clientes.
def clientes():  # Click ejecuta esta función al usar ese comando.
    agrupar_clientes()  # Primero crea las carpetas de cliente y mueve los .txt.
    agrupar_MRN() # Después crea las subcarpetas de MRN y mueve los .txt a su carpeta correspondiente.
    nombre_tipo()  # Finalmente renombra los .txt según su TIPO.

@main.command("borrar-clientes")  # Registra el comando borrar-clientes.
def borrar_clientes(): 
    carpeta = Path("clientes")  # Busca clientes/ desde la carpeta de la terminal.

    if carpeta.is_dir():  # Comprueba si existe la carpeta.
        rmtree(carpeta)  # Borra clientes/ con todos sus archivos y subcarpetas.
        print("Carpeta clientes/ borrada.") 
    else:  # Si la carpeta todavía no existe.
        print("Todavía no existe la carpeta clientes/.")  

@main.command("informe")  # Registra el comando informe.
def informe():  # Click ejecuta esta función al usar ese comando.

    carpeta = Path("clientes")  # Busca clientes/ desde la carpeta de la terminal.
    if not carpeta.is_dir():  # Comprueba si no existe la carpeta.
        print("Todavía no existe la carpeta clientes/.")
    else:  # Si la carpeta existe.
            texto = generar_informe()  # Genera el informe y lo guarda en informe.json y en informe.txt.
            print(texto)  # Muestra el informe en la terminal.
             
@main.command("borrar-informe")  # Registra el comando borrar-informe.
def borrar_informe(): 

    for nombre in ["informe.json", "informe.txt"]:  # Recorre los dos informes.
        archivo = Path(nombre)  # Busca el archivo en la carpeta actual.
        if archivo.is_file():  # Comprueba si el archivo existe.
            archivo.unlink()  # Borra ese archivo.
            print(f"{nombre} borrado.")  # Confirma cuál se ha borrado.
        else:  # Si el archivo falta, muestra un aviso y borra el otro.
            print(f"No se encontró el archivo {nombre}.")



if __name__ == "__main__":
    main()