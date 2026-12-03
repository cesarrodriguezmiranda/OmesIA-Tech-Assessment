from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
from shutil import copy2  # Librería nativa de Python, sirve para copiar archivos y conservar el original en inbox.

def agrupar_clientes():  # Crea carpetas de clientes y mueve los .txt a la carpeta correspondiente.

    origen = Path("inbox")  # Carpeta donde se encuentran los archivos .txt.
    salida = Path("clientes")  # Carpeta donde quedarán las carpetas de cada cliente.

    for documento in sorted(list(origen.glob("*.txt")) + list(origen.glob("*.tmp"))):  # Busca los .txt y .tmp de la carpeta de origen (inbox).

        texto = documento.read_text(encoding="utf-8-sig")  # Lee el contenido del archivo txt.
        cliente = ""  # Reinicia la variable cliente al empezar cada archivo.

        for linea in texto.splitlines():  # Lee el texto línea por línea.
            if linea.startswith("CLIENTE:"):  # Busca la línea que empieza con CLIENTE, así descartamos NIF-CLIENTE también.
                cliente = linea.split(":")[1]  # Toma lo que hay después de :
                break  # Deja de buscar tras encontrar el nombre.

        if not cliente or cliente == ".." or Path(cliente).name != cliente:  # Comprueba que el nombre encontrado no sirve para la carpeta.
            incidencias = salida / "incidencias"  # Construye carpeta de incidencias.
            incidencias.mkdir(parents=True, exist_ok=True)  # Crea o reutiliza la carpeta si hay más de un archivo con incidencias.
            copy2(documento, incidencias)  # Copia el archivo de inbox a clientes/incidencias y conserva su nombre.
            print(f"Revisa {documento.name} en {incidencias}.")  # Indica dónde revisar el archivo.
            continue  # Pasa al siguiente archivo.

        carpeta = salida / cliente  # Construye una ruta como clientes.
        carpeta.mkdir(parents=True, exist_ok=True)  # Crea la carpeta o reutiliza la existente.


        copy2(documento, carpeta)  # Copia el archivo desde inbox/ a la carpeta clientes y conserva su nombre.

