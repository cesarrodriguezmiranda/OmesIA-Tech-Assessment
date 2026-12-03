from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
from shutil import move  # Permite mover los documentos a incidencias.

def nombre_tipo():  # Cambia el nombre de cada documento según su tipo.

    clientes = Path("clientes")  # Carpeta clientes/.

    for carpeta_cliente in sorted(clientes.glob("*")):  # Recorre la carpeta de cada cliente.
        if not carpeta_cliente.is_dir() or carpeta_cliente.name == "incidencias": # Salta los archivos sueltos y la carpeta de incidencias.

            continue 
        documentos = list(carpeta_cliente.glob("*/*.txt"))  # Busca los .txt dentro de las subcarpetas de MRN, por eso se añade */*

        for documento in sorted(documentos):  # Recorre los documentos de este cliente.
            texto = documento.read_text(encoding="utf-8-sig")  # Lee el archivo.
            TIPO = ""  # Empieza vacío para cada documento.

            for linea in texto.splitlines():  # Revisa la ficha línea por línea.
                if linea.strip().startswith("TIPO:"):  # Busca la etiqueta del TIPO.
                    TIPO = linea.split(":")[1].strip()  # Guarda el valor que aparece tras :
                    break  

            if not TIPO or TIPO == ".." or Path(TIPO).name != TIPO:  # Comprueba que el valor del TIPO no es correcto para crear la carpeta.
                incidencias = clientes / "incidencias"  # Construye carpeta de incidencias.
                incidencias.mkdir(parents=True, exist_ok=True)  # Crea o reutiliza la carpeta si hay más de un archivo con incidencias.
                move(documento, incidencias)  # Mueve el archivo a clientes/incidencias al no tener TIPO válido.
                continue  # Deja este documento en su carpeta de cliente y pasa al siguiente.

            nuevo_nombre = TIPO + documento.suffix  # Crea el nombre TIPO.txt si la extensión es .txt.
            destino = documento.with_name(nuevo_nombre)  # Construye la nueva ruta en la misma carpeta.
            numero = 1  # Empieza por el primer sufijo, (1).

            while destino.exists() and destino != documento:  # Si otro archivo ocupa el nombre, prueba otro.
                nuevo_nombre = f"{TIPO} ({numero}){documento.suffix}"  # Forma TIPO (1).txt.
                destino = documento.with_name(nuevo_nombre)  # Construye la ruta que probará ahora.
                numero += 1  # Prepara el número siguiente por si estuviese ocupado.

            if destino != documento:  # Comprueba que el nombre va a cambiar.
                documento.rename(destino)  # Renombra la ficha.