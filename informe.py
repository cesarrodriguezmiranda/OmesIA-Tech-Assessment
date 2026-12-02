from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
import json # Librería nativa de Python para trabajar con archivos JSON. Permite guardar y leer datos en formato JSON.


def generar_informe():  # Genera el informe por MRN.

    obligatorios = ["DUA.txt", "FACTURA.txt", "PACKING.txt"]  # Nombres esperados para considerar un expediente completo.
    opcionales = ["TRANSPORTE.txt", "CERTORIGEN.txt"]  # Nombres de documentos que pueden aparecer pero son opcionales (sin ellos se puede considerar el expediente completo).
    esperados = obligatorios + opcionales  # Lista de todos los documentos que pueden aparecer en un expediente.
    informe = []  # Guarda un registro por cada MRN. Si revisa cinco carpetas de MRN, habrá cinco registros en la lista. Cada registro es un diccionario con los datos de ese expediente.

    for cliente in sorted(Path("clientes").glob("*")):  # Recorre las carpetas de clientes.
        if not cliente.is_dir() or cliente.name == "incidencias":  # Filtra las carpetas de cliente, para no entrar en incidencias.
            continue  # Pasa al siguiente cliente.

        for mrn in sorted(cliente.glob("*")):  # Recorre las subcarpetas de MRN del cliente.
            if not mrn.is_dir():  # Comprueba que sea una subcarpeta.
                continue  # Pasa a la siguiente ruta.

            encontrados = []  # Guarda los nombres de los archivos del MRN.
            for archivo in sorted(mrn.iterdir()):  # Recorre el contenido del MRN una vez.
                if archivo.is_file():  # Selecciona solo los archivos.
                    encontrados.append(archivo.name)  # Guarda el nombre del archivo en la lista encontrados.
            
            ausentes = []  # Guarda los documentos que faltan.
            estado = "Completo"  # Empieza asumiendo que el expediente está completo.

            for nombre in esperados:  # Revisa cada nombre esperado (tanto obligatorios como opcionales).
                if nombre not in encontrados:  # Comprueba si falta en la lista de nombres encontrados.
                    ausentes.append(nombre)  # Añade el nombre que falta a la lista ausentes.
                    if nombre in obligatorios:  # Comprueba si el documento que falta es obligatorio.
                        estado = "Incompleto"  # Marca el expediente como incompleto si falta un documento obligatorio.

            informe.append({  # Añade este expediente al informe.
                "MRN": mrn.name,  # Nombre de la carpeta del MRN.
                "Cliente": cliente.name,  # Nombre de la carpeta del cliente.
                "Documentos encontrados": encontrados,  # Nombres que se encontraron.
                "Documentos ausentes": ausentes,  # Nombres obligatorios que faltan.
                "Estado": estado,  # Completo o Incompleto.
            })
    for incidencia in sorted(Path("clientes/incidencias").glob("*")):  # Recorre la carpeta de incidencias.
        if incidencia.is_file():  # Selecciona solo los archivos.
            informe.append({  # Añade este expediente al informe.
                "Fichero": [incidencia.name],  # Guarda el nombre del archivo de incidencia.
                "Problema detectado": "Error al procesar el archivo.",  # Explica el motivo de la incidencia.
                "Decisión adoptada": "Revisar manualmente.",  # Sugiere la acción a realizar.
            })

# El siguiente bloque de código guarda el informe en un archivo JSON y en un archivo TXT, y devuelve el texto del informe para mostrarlo en la CLI.

    with open("informe.json", "w", encoding="utf-8") as archivo_json:  # Abre el JSON.
        json.dump(informe, archivo_json, indent=4, ensure_ascii=False)  # Guarda los datos en el archivo JSON.

    texto = ""  # Prepara el informe de texto.
    for expediente in informe:  # Recorre los MRN ya guardados en la lista.
        for campo, valor in expediente.items():  # Recorre los cinco campos en orden.
            if isinstance(valor, list):  # Comprueba si el valor es una lista de documentos.
                valor = ", ".join(valor) or "Ninguno"  # Une los nombres con comas.
            texto += f"{campo}: {valor}\n"  # Añade una línea para el campo.
        texto += "\n"  # Deja una línea en blanco entre expedientes.

    with open("informe.txt", "w", encoding="utf-8") as archivo_txt:  # Abre el TXT.
        archivo_txt.write(texto)  # Guarda el informe como texto.

    return texto  # Devuelve el informe para mostrarlo en la CLI.
