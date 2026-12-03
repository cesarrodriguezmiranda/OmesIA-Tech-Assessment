from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
import json # Librería nativa de Python para trabajar con archivos JSON. Permite guardar y leer datos en formato JSON.

def detectar_problema(fichero):  # Devuelve el problema que aparecerá en el informe como problema detectado.
    if fichero.suffix.lower() != ".txt":  # Comprueba la extensión del fichero, considero como válidos solo los txt, para unificar formatos.
        return "Documento no compatible"  # Marca los ficheros de otra extensión como no compatibles.

    texto = fichero.read_text(encoding="utf-8-sig")  # Lee todo el fichero como texto.
    contenido = texto.strip()  # Quita los espacios, tabulaciones y saltos de línea que pueda haber en los extremos.
    if not contenido:  # Comprueba si está vacío o solo tiene espacios y saltos de línea.
        return "Documento completamente vacío"  # Devuelve el problema detectado.

    etiquetas = ("TIPO:","MRN:", "FECHA:", "NIF-CLIENTE:", "CLIENTE:", "MERCANCIA:", "BULTOS:", "PESO-KG:")  # Campos que deberían aparecer en cada fichero para poder procesarse.
    for linea in contenido.splitlines():  # Revisa el contenido del fichero línea por línea.
        if linea.strip().startswith(etiquetas):  # Busca cualquiera de esas etiquetas.
            return "Campos Insuficientes"  # Reconoce una ficha que le falta alguno de esos campos.

    return "Contenido Erróneo"  # Hay texto, pero ninguna etiqueta conocida para la clasificación.

def generar_informe():  # Genera el informe para cada MRN.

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

# El siguiente bloque de código revisa la carpeta de incidencias y añade un registro al informe por cada fichero que haya allí.

    carpeta_incidencias = Path("clientes") / "incidencias"  # Localiza la carpeta de incidencias.

    for fichero in sorted(carpeta_incidencias.glob("*")):  # Recorre su contenido en orden.
        if fichero.is_file():  # Comprueba que sea un fichero.
            problema = detectar_problema(fichero)  # Obtiene el mensaje que le corresponde.
            
            informe.append({  # Añade el registro de incidencias de cada fichero al final del informe.
                "Fichero": fichero.name,  # Nombre del fichero.
                "Problema detectado": problema,  # Resultado de la función detectar_problema.
                "Decisión adoptada": f"Revisar manualmente {fichero.name} en la carpeta incidencias dentro de clientes.", #Imprime la decisión que se ha tomado para ese fichero.
            })

# El siguiente bloque de código guarda el informe en un archivo JSON y en un archivo TXT, y devuelve el texto del informe para mostrarlo en la CLI.

    with open("informe.json", "w", encoding="utf-8") as archivo_json:  # Abre informe.json.
        json.dump(informe, archivo_json, indent=4, ensure_ascii=False)  # Guarda los datos en el archivo JSON, con saltos de línea, sangría y tildes.

    texto = ""  # Prepara el informe de texto.
    for expediente in informe:  # Recorre los MRN ya guardados en la lista.
        for campo, valor in expediente.items():  # Recorre los cinco campos (MRN, CLIENTE,...) y sus valores en orden. Con items() se obtiene el par clave-valor de cada diccionario.
            if isinstance(valor, list):  # Comprueba si el valor es una lista de documentos. Documentos encontrados o documentos ausentes.
                valor = ", ".join(valor) or "Ninguno"  # Une los nombres con comas. Si el valor es una lista vacía, muestra "Ninguno".
            texto += f"{campo}: {valor}\n"  # Añade una línea de texto para cada campo y valor.
        texto += "\n"  # Deja una línea en blanco entre expedientes.

    with open("informe.txt", "w", encoding="utf-8") as archivo_txt:  # Abre el archivo informe.txt.
        archivo_txt.write(texto)  # Guarda el informe como archivo de texto.

    return texto  # Devuelve el informe para mostrarlo en la CLI.
