import click #librería para crear interfaces de línea de comandos


@click.group() #Crear grupo de comandos
def main():
    pass 

@main.command() #Crear comando 
def saluda_usuarios():
    print("¡Hola, usuarios!")

if __name__ == "__main__":
    main()