import unittest  # Herramienta nativa de Python para escribir y ejecutar tests.
from pathlib import Path  # Librería nativa de Python para trabajar con archivos y carpetas.

from click.testing import CliRunner  # Permite ejecutar comandos Click para probar la CLI desde un test.
from main import main  # Importa el grupo de comandos de la CLI.


class TestCLI(unittest.TestCase): 

    def test_comando_clientes(self):  # Comprueba   que la ejecución del comando clientes es correcta y se muestra en la terminal.
        runner = CliRunner()  # Prepara el ejecutor de comandos.

        with runner.isolated_filesystem():  # Crea y usa una carpeta temporal con un nombre automático y la usa como carpeta de trabajo durante la prueba.
            inbox = Path("inbox")  # Prepara la ruta de entrada de inbox.
            inbox.mkdir()  # Crea la carpeta inbox dentro de nuestra carpeta temporal.

            contenido = "CLIENTE: Textil Manresa SA\nMRN:26ESEBBLM0LPAL207U\nTIPO:TRANSPORTE\n"  # Prepara una ficha válida.
            (inbox / "ficha.txt").write_text(contenido, encoding="utf-8")  # Guarda la ficha dentro de inbox.
            contenido_incidencia = "MRN:26ESEBBLM0LPAL207U\nTIPO:TRANSPORTE\n"  # Ficha sin CLIENTE (con incidencia).
            (inbox / "ficha_sin_cliente.txt").write_text(contenido_incidencia, encoding="utf-8")  # Guarda la ficha.

            resultado = runner.invoke(main, ["clientes"])  # Ejecuta el comando clientes.
            self.assertEqual(resultado.exit_code, 0, resultado.output)  # Comprueba que terminó bien la ejecución del comando.
            
            arbol_esperado = "\n".join([  # Une las líneas del árbol de carpetas en el orden esperado.
                "clientes/",  # Carpeta principal.
                "    Textil Manresa SA/",  # Carpeta del cliente.
                "       26ESEBBLM0LPAL207U/",  # Carpeta del expediente.
                "           TRANSPORTE.txt",  # Ficha renombrada.
                "   incidencias/",  # Carpeta de incidencias.
                "       ficha_sin_cliente.txt",  # Ficha que acabó en incidencias.
            ])
            self.assertIn(arbol_esperado, resultado.output)  # Comprueba que el listado, el orden y la sangría son los esperados.

    def test_comando_informe(self):  # Comprueba que la CLI guarda y muestra el informe como debe.
        runner = CliRunner()  # Prepara el ejecutor de comandos.

        with runner.isolated_filesystem():  # Crea y usa una carpeta temporal con un nombre automático y la usa como carpeta de trabajo durante la prueba.
            expediente = Path("clientes") / "Textil Manresa SA" / "26ESEBBLM0LPAL207U"  # Prepara un expediente de prueba.
            expediente.mkdir(parents=True)  # Crea el expediente y sus carpetas superiores.
            (expediente / "FACTURA.txt").write_text("Prueba", encoding="utf-8")  # Crea una ficha.

            resultado = runner.invoke(main, ["informe"])  # Ejecuta el comando informe.

            self.assertEqual(resultado.exit_code, 0, resultado.output)  # Comprueba que terminó bien la ejecución del comando.
            self.assertIn("MRN: 26ESEBBLM0LPAL207U", resultado.output)  # Comprueba que la CLI muestra el expediente esperado.

    def test_comando_borrar_clientes(self):  # Comprueba que se borra la carpeta de clasificación.
        runner = CliRunner()  # Prepara el ejecutor de comandos.

        with runner.isolated_filesystem(): # Crea y usa una carpeta temporal con un nombre automático y la usa como carpeta de trabajo durante la prueba.
            clientes = Path("clientes")  # Prepara la ruta que se va a borrar.
            clientes.mkdir()  # Crea la carpeta clientes.
            (clientes / "ficha.txt").write_text("Copia", encoding="utf-8")  # Crea un archivo dentro.

            resultado = runner.invoke(main, ["borrar-clientes"])  # Ejecuta el comando de borrado.

            self.assertEqual(resultado.exit_code, 0, resultado.output)  # Comprueba que terminó bien la ejecución del comando.
            self.assertFalse(clientes.exists())  # Comprueba que la carpeta clientes desapareció.

    def test_comando_borrar_informe(self):  # Comprueba que se borran los dos informes.
        runner = CliRunner()  # Prepara el ejecutor de comandos.

        with runner.isolated_filesystem():  # Crea y usa una carpeta temporal con un nombre automático y la usa como carpeta de trabajo durante la prueba.
            informe_json = Path("informe.json")  # Prepara la ruta del JSON.
            informe_txt = Path("informe.txt")  # Prepara la ruta del txt.
            informe_json.write_text("[]", encoding="utf-8")  # Crea el JSON de prueba.
            informe_txt.write_text("Informe de prueba", encoding="utf-8")  # Crea el txt de prueba.

            resultado = runner.invoke(main, ["borrar-informe"])  # Ejecuta el comando de borrado.

            self.assertEqual(resultado.exit_code, 0, resultado.output)  # Comprueba que terminó bien.
            self.assertFalse(informe_json.exists())  # Comprueba que el JSON se borró.
            self.assertFalse(informe_txt.exists())  # Comprueba que el TXT se borró.