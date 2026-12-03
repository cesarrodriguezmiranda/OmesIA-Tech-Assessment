import os  # Permite cambiar la carpeta de trabajo durante la prueba de manera nativa.
import unittest # Herramienta nativa de Python para escribir y ejecutar tests.
from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.
from tempfile import TemporaryDirectory  # Permite crear una carpeta temporal de manera nativa.

from clasificacion_cliente import agrupar_clientes  # Importa la función para clasificar los archivos por clientes.
from clasificacion_MRN import agrupar_MRN  # Importa la función para clasificar las copias de los archivos por MRN.
from clasificacion_tipo import nombre_tipo  # Importa la función para renombrar los archivos según su TIPO.

class TestClasificacion(unittest.TestCase): 

    def comprobar_copia(self, contenido, destino, por_mrn=False, por_tipo=False, nombre_esperado="ficha.txt"):  # Comprueba que agrupar_clientes copia correctamente el archivo de inbox a la carpeta de clientes y conserva el original.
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
                agrupar_clientes()  # Clasifica la ficha por clientes.
                if por_mrn:  # Ejecuta la clasificación por MRN cuanndo el test lo indica.
                    agrupar_MRN()  # Mueve la copia a la subcarpeta del MRN.
                if por_tipo:  # Ejecuta la clasificación por tipo cuando el test lo indica.
                    nombre_tipo()  # Cambia el nombre de la copia según el TIPO.
            finally:  
                os.chdir(carpeta_anterior)  # Recupera la carpeta de trabajo original.

            copia = raiz / "clientes" / destino / nombre_esperado  # Ruta esperada de la copia.
            self.assertEqual(original.read_bytes(), datos_originales)  # Verifica que el fichero original está en inbox.
            self.assertEqual(copia.read_bytes(), datos_originales)  # Verifica que la copia está en la carpeta correspondiente.

    def test_cliente(self):  # Comprueba que la ficha se copia en la carpeta del cliente.
        contenido = "TIPO:TRANSPORTE\nMRN:26ESEBBLM0LPAL207U\nFECHA:2026-04-19\nNIF-CLIENTE:66061562L\nCLIENTE:Textil Manresa SA\nMERCANCIA:maquinaria agricola\nBULTOS:1\nPESO-KG:16344\n"  # Contenido de ejemplo de la ficha.
        self.comprobar_copia(contenido, "Textil Manresa SA")  # Espera la copia en clientes/Textil Manresa SA/.

    def test_incidencias(self):  # Comprueba que la ficha se copia en la carpeta de incidencias si no tiene cliente.
        contenido = "TIPO:TRANSPORTE\nMRN:26ESEBBLM0LPAL207U\nFECHA:2026-04-19\nNIF-CLIENTE:66061562L\nMERCANCIA:maquinaria agricola\nBULTOS:1\nPESO-KG:16344\n"  # Contenido de ejemplo de la ficha sin el campo CLIENTE.
        self.comprobar_copia(contenido, "incidencias")  # Espera la copia en clientes/incidencias/.

    def test_mrn(self):  # Comprueba que la ficha acaba clasificada en la subcarpeta del MRN.
        contenido = "CLIENTE:Textil Manresa SA\nMRN:26ESEBBLM0LPAL207U\n"  # Campos de prueba.
        destino = Path("Textil Manresa SA") / "26ESEBBLM0LPAL207U"  # Ruta dentro de clientes/.
        self.comprobar_copia(contenido, destino, por_mrn=True)  # Ejecuta la clasificación por MRN y cliente.

    def test_incidencias_mrn(self):  # Comprueba que la ficha acaba en la carpeta de incidencias si no tiene MRN pero sí tiene cliente.
        contenido = "CLIENTE:Textil Manresa SA\n"  # Contenido de ejemplo de la ficha sin el campo MRN.
        self.comprobar_copia(contenido, "incidencias", por_mrn=True)  # Espera la copia en clientes/incidencias/.

    def test_tipo(self):  # Comprueba que la ficha acaba renombrada según su TIPO.
        contenido = "CLIENTE:Textil Manresa SA\nMRN:26ESEBBLM0LPAL207U\nTIPO:TRANSPORTE\n"  # Contenido de ejemplo de la ficha con el campo TIPO.
        destino = Path("Textil Manresa SA") / "26ESEBBLM0LPAL207U"  # Ruta dentro de clientes/.
        self.comprobar_copia(contenido, destino, por_mrn=True, por_tipo=True, nombre_esperado="TRANSPORTE.txt")  # Ejecuta la clasificación por MRN y cliente y renombra según TIPO.

    def test_incidencias_tipo(self):  # Comprueba que la ficha acaba en la carpeta de incidencias si no tiene TIPO pero sí tiene cliente y MRN.
        contenido = "CLIENTE:Textil Manresa SA\nMRN:26ESEBBLM0LPAL207U\n"  # Contenido de ejemplo de la ficha sin el campo TIPO.
        self.comprobar_copia(contenido, "incidencias", por_mrn=True, por_tipo=True)  # Espera la copia en clientes/incidencias/.