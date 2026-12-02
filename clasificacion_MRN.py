from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
from shutil import move  # Permite mover los documentos a las subcarpetas de MRN.

def agrupar_MRN():  # Organiza los documentos por expedientes según el MRN dentro de cada cliente.

    clientes = Path("clientes")  # Carpeta clientes/.

    for carpeta_cliente in sorted(clientes.glob("*")):  # Recorre la carpeta de cada cliente.
        if not carpeta_cliente.is_dir() or carpeta_cliente.name == "incidencias": # Salta los archivos sueltos y la carpeta de incidencias.

            continue 
        documentos = list(carpeta_cliente.glob("*.txt"))  # Busca los .txt de este cliente.

        for documento in sorted(documentos):  # Recorre los documentos de este cliente.
            texto = documento.read_text(encoding="utf-8-sig")  # Lee el archivo.
            MRN = ""  # Empieza vacío para cada documento.

            for linea in texto.splitlines():  # Revisa la ficha línea por línea.
                if linea.strip().startswith("MRN:"):  # Busca la etiqueta del MRN.
                    MRN = linea.split(":")[1].strip()  # Guarda el valor que aparece tras :
                    break  

            if not MRN or MRN == ".." or Path(MRN).name != MRN:  # Comprueba que el valor del MRN es correcto para crear la carpeta.
                print(f"Revisa el MRN en {documento.name}.")  # Avisa de qué documento toca revisar.
                continue  # Deja este documento en su carpeta de cliente y pasa al siguiente.

            carpeta_MRN = carpeta_cliente / f"{MRN}"  # Escribe el nombre de la subcarpeta de cada cliente: MRN_XXXX
            carpeta_MRN.mkdir(exist_ok=True)  # Crea la subcarpeta o reutiliza la existente.
            destino = carpeta_MRN / documento.name  # Construye la ruta final de la ficha.
            move(documento, carpeta_MRN)  # Mueve la copia a su carpeta de MRN y conserva su nombre. 