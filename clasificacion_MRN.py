from pathlib import Path  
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

            carpeta_MRN = carpeta_cliente / f"MRN_{MRN}"  # Escribe el nombre de la subcarpeta de cada cliente: MRN_XXXX
            carpeta_MRN.mkdir(exist_ok=True)  # Crea la subcarpeta o reutiliza la existente.
            destino = carpeta_MRN / documento.name  # Construye la ruta final de la ficha.
            move(documento, carpeta_MRN)  # Mueve la copia a su carpeta de MRN y conserva su nombre.

    if clientes.is_dir():  # Comprueba que existe la carpeta clientes/.
        print("\nclientes/")  # Deja una línea en blanco y muestra la carpeta principal.

        for ruta in sorted(clientes.iterdir()):  # Recorre el contenido de clientes/ en orden.
            if ruta.is_dir():  # Muestra solo las subcarpetas.
                print(f"   {ruta.name}/")  # Escribe el nombre de la carpeta de cada cliente.

                for subcarpeta in sorted(ruta.iterdir()):  # Entra en la carpeta del cliente.
                    if subcarpeta.is_dir():  # Selecciona solo las subcarpetas.
                        print(f"       {subcarpeta.name}/")  # Muestra cada carpeta de MRN.

    else:  # Entra aquí si todavía no existe clientes/.
        print("Todavía no se ha creado la carpeta clientes/")