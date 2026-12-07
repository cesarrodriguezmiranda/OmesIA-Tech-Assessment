import unittest  # Herramienta nativa de Python para escribir y ejecutar tests.
import json   # Librería nativa de Python para trabajar con archivos JSON. Permite guardar y leer datos en formato JSON.
import os  # Permite cambiar la carpeta de trabajo durante la prueba de manera nativa.
from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
from tempfile import TemporaryDirectory  # Permite crear una carpeta temporal de manera nativa.

from informe import detectar_problema, generar_informe  # Importa las funciones que se van a probar.

obligatorios = ["DUA.txt", "FACTURA.txt", "PACKING.txt"]  # Los tres documentos obligatorios para considerar completo el expediente.
opcionales = ["TRANSPORTE.txt", "CERTORIGEN.txt"]  #Los documentos opcionales para el expediente.

class TestInforme(unittest.TestCase):  

    def test_txt_vacio(self):  # Test para comprobar que la función detectar_problema devuelve el mensaje correcto para un fichero .txt vacío.
        with TemporaryDirectory() as carpeta:  # Crea una carpeta que se borra al salir del with.
            fichero = Path(carpeta) / "vacio.txt"  # Prepara la ruta del fichero.
            fichero.write_text("", encoding="utf-8")  # Crea el fichero vacío.

            resultado = detectar_problema(fichero)  # Ejecuta la función con ese fichero.

            self.assertEqual(resultado, "Documento completamente vacío") # Compara el mensaje que devuelve la función con el esperado.

    def test_txt_sin_etiquetas(self):  # Test para comprobar que la función detectar_problema devuelve el mensaje correcto para un fichero .txt con texto pero sin etiquetas conocidas.
        with TemporaryDirectory() as carpeta:  # Crea una carpeta temporal que se borra al salir del with.
            fichero = Path(carpeta) / "sin_etiquetas.txt"  # Prepara la ruta del fichero.
            fichero.write_text("Este es un texto de prueba sin etiquetas.", encoding="utf-8")  # Crea el fichero con texto, pero sin etiquetas.

            resultado = detectar_problema(fichero)  # Ejecuta la función con ese fichero.

            self.assertEqual(resultado, "Contenido erróneo")  # Compara el mensaje que devuelve la función con el esperado.

    def test_txt_etiquetas_incompletas(self):  # Test para comprobar que la función detectar_problema devuelve el mensaje correcto para un fichero .txt que no tiene todas las etiquetas necesarias para la clasificación.
        with TemporaryDirectory() as carpeta:  # Crea una carpeta que se borra al salir del with.
            fichero = Path(carpeta) / "incompleto.txt"  # Prepara la ruta del fichero.
            contenido = "TIPO: Documento de prueba\nMRN: 12345\n"  # Contenido con algunas etiquetas pero falta CLIENTE, no se puede clasificar.
            fichero.write_text(contenido, encoding="utf-8")  # Crea el fichero con contenido incompleto.

            resultado = detectar_problema(fichero)  # Ejecuta la función con ese fichero.

            self.assertEqual(resultado, "Campos insuficientes para la clasificación")  # Compara el mensaje que devuelve la función con el esperado.

    def test_archivo_no_compatible(self):  # Test para comprobar que la función detectar_problema devuelve el mensaje correcto para un fichero .txt con todas las etiquetas.
        with TemporaryDirectory() as carpeta:  # Crea una carpeta que se borra al salir del with.
            fichero = Path(carpeta) / "no_compatible.tmp"  # Prepara la ruta del fichero.
            contenido = ( "Este es un ejemplo de un texto contenido por un archivo no compatible." )  # Contenido de archivo no compatible.

            fichero.write_text(contenido, encoding="utf-8")  # Crea el fichero con contenido completo.

            resultado = detectar_problema(fichero)  # Ejecuta la función con ese fichero.

            self.assertEqual(resultado, "Documento no compatible")  # Compara el mensaje que devuelve la función con el esperado.

    def generar_informe_de_prueba(self, cliente, mrn, nombres):  # Crea un expediente de prueba.
        with TemporaryDirectory() as temporal:  # Crea una carpeta temporal (se borra al salir del with).
            raiz = Path(temporal)  # Convierte la ruta temporal en un Path. Para poder unirla usando /.
            carpeta = raiz / "clientes" / cliente / mrn  # Construye la sucesión de carpetas completa.
            carpeta.mkdir(parents=True)  # Crea la ruta y permite crear las carpetas superiores (la del nombre del cliente y la carpeta clientes).

            for nombre in nombres:  # Recorre los documentos que quiero probar a que estén presentes en ese expediente.
                (carpeta / nombre).write_text("Prueba", encoding="utf-8")  # Crea cada archivo .txt en la ruta clientes\nombre_cliente\MRN\XXXX.txt, con un texto genérico "Prueba".

            carpeta_anterior = Path.cwd()  # Guarda la carpeta de trabajo actual.
            try:  # Genera el informe con los datos de prueba desde la carpeta temporal.
                os.chdir(raiz)  # Hace que generar_informe busque clientes/ en la carpeta temporal.
                generar_informe()  # Escribe los dos informes de prueba, txt y json.
            finally: 
                os.chdir(carpeta_anterior)  # Recupera la carpeta de trabajo original.

            json_generado = (raiz / "informe.json").read_text(encoding="utf-8")  # Lee el JSON.
            informe = json.loads(json_generado)  # Convierte el JSON en una lista de expedientes.
            texto = (raiz / "informe.txt").read_text(encoding="utf-8")  # Lee el informe de texto.
            self.assertEqual(len(informe), 1)  # Comprueba que hay un expediente en ese informe (esperamos solo uno por que estamos generando solo una carpeta para la prueba).
            return informe[0], texto  # Devuelve el expediente y el texto a la prueba.

    def test_informe_completo(self):  # Crea un expediente con los tres documentos obligatorios.
        expediente, texto = self.generar_informe_de_prueba("Textil Manresa SA", "26ESEBBLM0LPAL207U", obligatorios) # Genera el informe de prueba. 

        self.assertEqual(expediente["MRN"], "26ESEBBLM0LPAL207U")  # Comprueba el nombre de la carpeta del MRN.
        self.assertEqual(expediente["Cliente"], "Textil Manresa SA")  # Comprueba el nombre del cliente.
        self.assertCountEqual(expediente["Documentos encontrados"], obligatorios)  # Comprueba que están los tres.
        self.assertCountEqual(expediente["Documentos ausentes"], opcionales)  # Comprueba que faltan los opcionales.
        self.assertEqual(expediente["Estado"], "Completo")  # Los tres obligatorios están presentes, entonces está completo.
        self.assertIn("Estado: Completo", texto)  # El estado también aparece en el txt.

    def test_informe_incompleto(self):  # Deja fuera el tercer documento obligatorio.
        presentes = obligatorios[:2] + opcionales  # Toma los dos primeros obligatorios y todos los opcionales.
        ausentes = [obligatorios[2]]  # El tercer obligatorio es el único que debe faltar.
        expediente, texto = self.generar_informe_de_prueba("Congelados Atlantico SA", "26ESWVVCU6XUX2LFAK", presentes)

        self.assertEqual(expediente["MRN"], "26ESWVVCU6XUX2LFAK")  # Comprueba el MRN.
        self.assertEqual(expediente["Cliente"], "Congelados Atlantico SA")  # Comprueba el cliente de este expediente.
        self.assertCountEqual(expediente["Documentos encontrados"], presentes)  # Aparecen los creados.
        self.assertCountEqual(expediente["Documentos ausentes"], ausentes)  # Falta el tercero.
        self.assertEqual(expediente["Estado"], "Incompleto")  # Falta un documento obligatorio.
        self.assertIn("Estado: Incompleto", texto)  # El estado también aparece en el TXT.
