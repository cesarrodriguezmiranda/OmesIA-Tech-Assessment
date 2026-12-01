from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
from shutil import move  # Librería nativa de Python también, sirve para mover archivos.

def agrupar_clientes():
    """Crea carpetas de clientes y mueve los .txt a la carpeta correspondiente."""

    origen = Path("inbox")  # Carpeta donde se encuentran los archivos .txt.
    salida = Path("clientes")  # Carpeta donde quedarán las carpetas de cada cliente.

    for documento in sorted(origen.glob("*.txt")):  # Busca los .txt de la carpeta de origen (inbox).

        texto = documento.read_text(encoding="utf-8-sig")  # Lee el contenido del archivo txt.
        cliente = ""  # Reinicia la variable cliente al empezar cada archivo.

        for linea in texto.splitlines():  # Lee el texto línea por línea.
            if linea.startswith("CLIENTE:"):  # Busca la línea que empieza con CLIENTE, así descartamos NIF-CLIENTE.
                cliente = linea.split(":")[1]  # Toma lo que hay después de :
                break  # Deja de buscar tras encontrar el nombre.

        if not cliente or cliente == ".." or Path(cliente).name != cliente:  # Comprueba que el nombre encontrado sirve para la carpeta.
            print(f"Revisa el campo CLIENTE en {documento.name}.")  # Avisa qué ficha revisar.
            continue  # Pasa al siguiente archivo.

        carpeta = salida / cliente  # Construye una ruta como clientes.
        carpeta.mkdir(parents=True, exist_ok=True)  # Crea la carpeta o reutiliza la existente.

        destino = carpeta / documento.name  # Intenta conservar el nombre del archivo.
    # numero = 2  # Primer número que se añadirá si el nombre ya está ocupado.
    #  while destino.exists():  # Busca un nombre libre para conservar ambos archivos.
    #      destino = carpeta / f"{documento.stem}_{numero}{documento.suffix}"  # Ejemplo ficha_2.txt.
    #      numero += 1  # Prepara el siguiente número por si también está ocupado.

        move(documento, carpeta)  # Traslada el archivo desde inbox/ a la carpeta y conserva su nombre.