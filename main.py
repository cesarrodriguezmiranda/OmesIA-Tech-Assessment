import click #librería para crear interfaces de línea de comandos

from clasificacion_cliente import agrupar_clientes  # Importa la función de clasificación.

@click.group() #Crear grupo de comandos
def main():
    pass 

@main.command() #Crear comando 
def saluda_usuarios():
    print("¡Hola, usuarios!")


@main.command("clientes")  # Registra el comando clientes.
def clientes():  # Click ejecuta esta función al usar ese comando.
    agrupar_clientes()  # Crea las carpetas de cliente y mueve los .txt.

if __name__ == "__main__":
    main()