# OmesIA-Tech-Assessment

## Índice

- [Introducción](#introducción)
- [Instrucciones de arranque](#instrucciones-de-arranque)
- [Comandos CLI](#comandos-cli)
- [Documentación del proceso de pensamiento y decisiones tomadas](#documentación-del-proceso-de-pensamiento-y-decisiones-tomadas)
  - [Organización y clasificación de documentos](#organización-y-clasificación-de-documentos-1)
  - [Generación del informe](#generación-del-informe-1)
  - [Tests](#tests)

## Introducción

Este repositorio ha sido creado con la misión de resolver el caso de la prueba técnica para el puesto de Software Developer de OmnesIA. En esta prueba se nos pide desarrollar una aplicación de línea de comandos que procese el contenido de un directorio inbox/, que contiene distintos documentos. Los objetivos que se nos plantean para la CLI son:

- Clasificar los documentos.
- Organizar los archivos por cliente y expediente.
- Generar un informe con el estado de los expedientes.
- Detectar y reportar documentos que no puedan procesarse.
- Poder ejecutarse varias veces sin producir resultados inconsistentes.

En el apartado de documentación del proceso de pensamiento y decisiones tomadas se desarrolla cómo se ha logrado cumplir cada uno de los objetivos.

## Instrucciones de arranque

En esta sección se comentan los comandos necesarios para llevar a cabo la puesta a punto del proyecto en un entorno Windows (los comandos están escritos para la PowerShell).

**1/ Clonar el repositorio**

```powershell
git clone https://github.com/cesarrodriguezmiranda/OmesIA-Tech-Assessment.git
```

**2/ Desde la raíz del proyecto creamos un entorno virtual**

```powershell
python -m venv env
```

**3/ Activamos el entorno virtual**

```powershell
.\env\Scripts\Activate.ps1
```

**4/ Instalamos la dependencia externa Click para la CLI (su uso está justificado en la última sección)**

```powershell
pip install click
```

Una vez realizados estos pasos, ya estamos listos para trabajar con el proyecto y ejecutar cada comando de la CLI desarrollada.

## Comandos CLI

En esta sección se redactan los comandos desarrollados para la CLI y sus funciones. Dentro de los comandos que podemos ejecutar en la CLI encontramos:

### Organización y clasificación de documentos

```powershell
python main.py clientes
```

Lleva a cabo la organización de los archivos por cliente y expediente, además de la clasificación de cada archivo según su tipo. Al ejecutarlo, se muestra en la terminal un árbol con el desglose de carpetas, siguiendo esta estructura:

```text
clientes/
    cliente1/
        expediente1/
            tipo1.txt
            tipo2.txt
        expediente2/
            tipo1.txt
    cliente2/
        expediente1/
    ...
    incidencias/
        doc1.txt
        ...
```

Si se quiere ejecutar de nuevo el comando clientes, se debe ejecutar primero el comando borrar-clientes.

### Borrado de la carpeta clientes

```powershell
python main.py borrar-clientes
```

Si todavía no se ha creado la carpeta clientes, salta el siguiente aviso:

```text
Todavía no existe la carpeta clientes/
```

### Generación del informe

```powershell
python main.py informe
```

Aviso: Se necesita ejecutar primero el comando clientes. Si no se ha ejecutado el comando clientes, se muestra lo siguiente por pantalla:

```text
Todavía no existe la carpeta clientes/
```

Genera el informe que debe incluir el programa. Se generan tanto un archivo informe.json como un archivo informe.txt en la raíz del proyecto. En la terminal se muestra por pantalla el contenido de informe.txt, con los siguientes campos para cada expediente:

```text
MRN:
Cliente:
Documentos encontrados:
Documentos ausentes:
Estado:
```

Al final del informe se desarrollan las incidencias, con la siguiente estructura para cada una:

```text
Fichero:
Problema detectado:
Decisión adoptada:
```

El archivo informe.json tiene las mismas estructuras.

### Borrado de los informes

```powershell
python main.py borrar-informe
```

Si todavía no se han generado los informes, muestra las siguientes líneas por pantalla:

```text
No se encontró el archivo informe.json.
No se encontró el archivo informe.txt.
```

Si existe uno de los informes y el otro no, muestra el nombre del archivo que sí existe como borrado y el que no existe como no encontrado. De la siguiente forma:

```text
No se encontró el archivo informe.json.
informe.txt borrado.
```

Si existen ambos informes, se muestra el siguiente mensaje:

```text
informe.json borrado.
informe.txt borrado.
```

## Documentación del proceso de pensamiento y decisiones tomadas

En esta sección se documenta el proceso de pensamiento, el desarrollo de la idea y las principales decisiones tomadas para la resolución del caso propuesto.

El inicio del proceso fue comprender el enunciado y la carpeta inbox que había recibido. Fui abriendo los diferentes ficheros, entendiendo lo que contenían y lo que tenía que hacer con ellos. Una vez entendido todo, comencé a trabajar en el repositorio.

La primera decisión que debía tomar era qué lenguaje de programación utilizar. Me decanté por Python, al ser el lenguaje con el que he estado trabajando en otros proyectos y con el que mejor me desenvuelvo. Luego comencé a construir la CLI. Tras documentarme sobre las posibilidades que tenía para construirla, encontré dos opciones, hacerla con argparse o hacerla con Click. La ventaja de argparse es que es una librería nativa de Python. Sin embargo, Click aporta una mejor lectura de código al usar decoradores. Esto nos simplifica mucho a la hora de leer la función de cada comando, ya que aparece todo junto, sin tener que buscar en otra parte del archivo dónde se configuró el parser, que es lo que nos pasaría si usásemos argparse. Además, Click es la librería que se suele usar para CLI medianas o grandes y más profesionales.

### Organización y clasificación de documentos

Añadí la carpeta inbox al repositorio para procesar sus documentos. Al no poder usar bases de datos, busqué la forma de hacerlo procesando los datos directamente de la carpeta. Mi primera idea consistía en hacerlo con agentes de IA coordinados que leyesen cada campo de los documentos TXT. Esta idea la descarté rápidamente, ya que uno de los requisitos que se marcaban en el enunciado era que la aplicación debía poder ejecutarse varias veces sin producir resultados inconsistentes, además de que podría llegar a ser un proceso lento si lo hiciésemos de esa forma y eso no nos interesaba.

Para evitar enfrentarnos a inconsistencias, busqué si había alguna opción priorizando no usar herramientas externas. Ahí encontré la opción de hacerlo con pathlib, una librería nativa de Python hecha para recorrer archivos y carpetas. Aproveché este recurso para construir mi idea, que consiste en realizar tres clasificaciones diferentes, recorriendo cada archivo y extrayendo su texto.

La primera clasificación es por el campo CLIENTE. El programa recorre los archivos de inbox y lee el campo CLIENTE de cada uno. Con ese valor, crea una subcarpeta con el nombre del cliente dentro de clientes (carpeta que se crea para agrupar todas las subcarpetas) o reutiliza la que ya existe. Allí guarda una copia del archivo (para no perder los datos en crudo de los que disponemos) y conserva el original en inbox. Al revisar los documentos de entrada, encontré archivos .txt y .tmp, así que incluí ambas extensiones en el recorrido de esta primera clasificación. 

Una vez finalizada la clasificación por clientes, se realiza una clasificación por MRN siguiendo un proceso similar a lo que hacemos con los clientes. En este caso, aprovechando que ya están clasificados por clientes, se crean subcarpetas nombradas con el número que aparece en el campo MRN de cada fichero y se mueven los ficheros a sus subcarpetas correspondientes.

Al observar los nombres de cada archivo de inbox, vi que la mayoría empezaba por el tipo seguido de su número de expediente, por lo que en un inicio valoré dejar ese nombre tal cual en el documento al ser ya identificativo. Esta opción la descarté porque no siempre era así, al empezar algunos por FRA sin ser estas siglas identificativas de ningún tipo de documento con el que estamos trabajando. Esto me llevó a realizar un paso más en la organización y clasificación de ficheros, leer el campo TIPO dentro de cada documento y asignarle como nombre ese mismo campo para tenerlos todos bajo un mismo criterio y organizados de forma clara. Esto nos facilita también la construcción del informe que se nos solicita, una de las razones por las que seguí esta organización en carpetas y subcarpetas.

Al probar la función encargada de la clasificación por tipos, salía un error indicando que ya había documentos dentro de un mismo expediente que eran del mismo tipo. En un caso era que se habían corregido los bultos, así que tomé la decisión de guardar ambos y, si coinciden en nombre, guardar un (1) detrás del nombre, si el (1) está ocupado, añadir un (2) y así sucesivamente. Es verdad que esto no representa cuál de los dos es el documento correcto, por lo que quedaría pendiente de una revisión manual el comprobar las diferencias de los documentos coincidentes y seleccionar el correcto. 

Para probar que funcionaba bien la clasificación por clientes, MRN y tipo, lo que hice fue crear un comando en CLI y ver que todo se imprimía bien por pantalla en la terminal. Al ejecutar la prueba la primera vez, me saltó el aviso:

```text
Revisa el campo CLIENTE en notas_reunion.txt.
Revisa el campo CLIENTE en vacio.txt.
```

Esto se debía a que el campo CLIENTE en estos archivos no existía, así que tuve que cambiar la función de clasificación para meterlos en una carpeta llamada incidencias, aprovechando también que se nos solicitaba su aparición en el informe y que, al ejecutar el comando, saliese todo clasificado aunque este campo no saliese en estos documentos. La funcionalidad de mandar el archivo a la carpeta incidencias se añadió también a la clasificación por MRN y TIPO, ya que también pueden faltar estos campos independientemente de que existan o no los otros.

### Generación del informe

A la hora de realizar el informe, al pensar cómo podría hacerlo, se me ocurrieron dos posibilidades. Una era hacerlo directamente con Python, usando solamente print, o hacerlo con import json, de manera que se creasen los datos de forma estructurada. Tras valorar ambas y ver que eran correctas, pensé que, aunque pudiese ser un poco más tedioso, lo más óptimo para el caso que estamos evaluando sería tener los datos estructurados, ya que, mirando más allá del enunciado del caso, consideraba que este informe no sería el fin de la cadena de estos documentos y, por tanto, no sería tan útil tener simplemente un texto plano que se imprimiese por pantalla. Creo que sería mucho más útil tenerlo estructurado, ya que esto ofrece muchas posibilidades para trabajar con el informe posteriormente, pasándoselo a un modelo IA, a una página web o cualquier otra opción. Tener la información guardada de forma pura y ordenada nos permite todo esto.

El problema es que es poco legible por CLI. Un JSON es más tedioso de ver y entender y quería imprimirlo en la CLI como texto normal, así que consideré que la mejor opción sería elaborar un JSON y también un TXT. Tras valorar la viabilidad de generar ambos ficheros y observar que era posible, mi propuesta fue que en la misma ejecución del comando se generasen el JSON y el TXT, mostrando por pantalla en la terminal el archivo informe.txt y guardando tanto el TXT como el JSON en la raíz del proyecto.

Para generar el informe, se me ocurrió lo siguiente aprovechando la clasificación hecha anteriormente, habiendo extraído los datos de cliente y MRN a nombres de carpetas. La idea consiste en recorrer las subcarpetas de MRN de cada cliente e imprimir el nombre de cada una de ellas en un campo MRN del informe, por ejemplo, MRN: XXXX, luego aprovechar e imprimir en un campo Cliente debajo de cada MRN el cliente de cada MRN, aprovechando que eso es leer el nombre de la carpeta en la que están las carpetas de los MRN, y luego entrar dentro de cada MRN y observar los ficheros que hay ahí, leyendo de nuevo el nombre, pero esta vez de cada fichero, ya que de esa manera sabemos si el expediente contiene el DUA, el FACTURA y el PACKING para considerarlo como completo, o si falta alguno de estos para considerarlo incompleto. También pueden aparecer el TRANSPORTE y el CERTORIGEN, pero estos son opcionales. De esta forma, aparece un campo que dice documentos encontrados, imprimiendo el nombre de los ficheros de dentro de esa carpeta y otro de documentos ausentes con los que faltan y, finalmente, debajo de estos se encuentra el campo estado, que dice si el expediente está completo o incompleto.

Al final del informe se añaden las incidencias, con los campos fichero, indicando el nombre del archivo con problemas, problema detectado, existiendo 4 tipos de problemas, documento no compatible, para archivos que no sean TXT, documento completamente vacío, para archivos que no contengan texto, campos insuficientes para la clasificación, para documentos a los que les falte uno o varios de los campos requeridos para la clasificación (CLIENTE, MRN y TIPO), aunque no existía ninguno en la carpeta inbox, lo añadí considerando que era otro de los problemas que podían aparecer y, finalmente, contenido erróneo, para archivos que contengan texto, pero no esté relacionado con lo esperado.

El campo decisión adoptada imprime la línea "Revisar manualmente {fichero.name} en la carpeta incidencias dentro de clientes.", ya que consideré que esos archivos, antes de tomar cualquier acción con ellos, debían ser revisados por algún empleado.

Al pensar cómo abordar estos campos del informe, pensé en otras dos opciones para hacerlo. La primera consistía en fijar en problema detectado error al procesar el archivo y en decisión adoptada revisar manualmente. Esta opción fue descartada porque la consideré demasiado genérica. La segunda opción consistía en entrar yo en cada archivo de error y asignar a cada archivo su problema, pero esto lo consideré demasiado cerrado al caso que estamos planteando.

Como para realizar el informe nos aprovechamos de la clasificación por carpetas, necesitamos que en la CLI se ejecute primero el comando clientes para generar la estructura por carpetas y ya luego generar el informe.

### Tests

Los tests se encargan de probar las funciones y posibilidades de cada función con la que se trabaja en el proyecto. Para trabajar con los tests que requieren de carpetas y archivos, en vez de usar los reales, creamos réplicas temporales, para no ensuciar el proyecto ni modificar los archivos en crudo. Para ejecutarlos se hace con los siguientes comandos:

**Tests del proyecto todos a la vez**

```powershell
python -m unittest discover -s tests -p "*_test.py" -v
```

**Tests clasificación**

```powershell
python -m unittest discover -s tests -p "clasificacion_test.py" -v
```

En este banco de tests se prueba que se copia correctamente el archivo de la carpeta inbox a la carpeta clientes y se conserva el original, que se copia correctamente en la carpeta del cliente correspondiente, luego del MRN y, finalmente, que la ficha acaba renombrada según su TIPO. También se prueba que se copia correctamente en la carpeta de incidencias si falta el campo cliente, si existe CLIENTE pero no MRN y si no tiene TIPO pero sí CLIENTE y MRN.

**Tests informe**

```powershell
python -m unittest discover -s tests -p "informe_test.py" -v
```

En este banco de tests se prueba que la función detectar_problema devuelve los 4 resultados posibles, que se generan correctamente los archivos informe.txt e informe.json y, finalmente, que se comprueba correctamente el estado del expediente según esté completo o incompleto, imprimiendo correctamente los documentos encontrados y ausentes, además del MRN y CLIENTE correspondientes.

**Tests CLI**

```powershell
python -m unittest discover -s tests -p "cli_test.py" -v
```

En este banco de tests se prueba que el comando clientes muestra correctamente en la terminal el árbol de carpetas, que el comando informe muestra correctamente el informe en la terminal y que se borran la carpeta clientes y los archivos informe.txt e informe.json una vez generados.