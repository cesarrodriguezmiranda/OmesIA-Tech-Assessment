import os  # Permite cambiar la carpeta de trabajo durante la prueba de manera nativa.
import unittest # Herramienta nativa de Python para escribir y ejecutar tests.
from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
from tempfile import TemporaryDirectory  # Permite crear una carpeta temporal de manera nativa.

from clasificacion_cliente import agrupar_clientes  # Importa la función para clasificar los archivos por clientes.

class TestClasificacion(unittest.TestCase): 

    def comprobar_copia(self, contenido, destino):  # Comprueba que agrupar_clientes copia correctamente el archivo de inbox a la carpeta de clientes y conserva el original.
        with TemporaryDirectory() as temporal:  # Crea una carpeta temporal que se borra al salir del with.
            raiz = Path(temporal)  # Convierte la ruta temporal en un Path. Para poder unirla usando /.
            inbox = raiz / "inbox"  # Prepara la ruta de entrada de inbox.
            inbox.mkdir()  # Crea la carpeta inbox.
            original = inbox / "ficha.txt"  # Indica que la ficha se guardará en inbox.
            original.write_text(contenido, encoding="utf-8")  # Escribe la ficha de prueba.
            datos_originales = original.read_bytes()  # Guarda el contenido exacto antes de clasificar, para poder compararlo después con la copia.

            carpeta_anterior = Path.cwd()  # Guarda la carpeta de trabajo actual.
            try:  # Ejecuta la clasificación desde la carpeta temporal.
                os.chdir(raiz)  # Hace que agrupar_clientes encuentre el inbox de prueba.
                agrupar_clientes()  # Clasifica la ficha.
            finally:  
                os.chdir(carpeta_anterior)  # Recupera la carpeta de trabajo original.

            copia = raiz / "clientes" / destino / original.name  # Ruta esperada de la copia.
            self.assertEqual(original.read_bytes(), datos_originales)  # Verifica que el fichero original está en inbox.
            self.assertEqual(copia.read_bytes(), datos_originales)  # Verifica que la copia está en la carpeta correspondiente.

    def test_copia_cliente(self):  # Comprueba que la ficha se copia en la carpeta del cliente.
        contenido = "TIPO:TRANSPORTE\nMRN:26ESEBBLM0LPAL207U\nFECHA:2026-04-19\nNIF-CLIENTE:66061562L\nCLIENTE:Textil Manresa SA\nMERCANCIA:maquinaria agricola\nBULTOS:1\nPESO-KG:16344\n"  # Contenido de ejemplo de la ficha.
        self.comprobar_copia(contenido, "Textil Manresa SA")  # Espera la copia en clientes/Textil Manresa SA/.

    def test_copia_incidencias(self):  # Comprueba que la ficha se copia en la carpeta de incidencias si no tiene cliente.
        contenido = "TIPO:TRANSPORTE\nMRN:26ESEBBLM0LPAL207U\nFECHA:2026-04-19\nNIF-CLIENTE:66061562L\nMERCANCIA:maquinaria agricola\nBULTOS:1\nPESO-KG:16344\n"  # Contenido de ejemplo de la ficha sin el campo CLIENTE.
        self.comprobar_copia(contenido, "incidencias")  # Espera la copia en clientes/incidencias/.