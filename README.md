# Omesia-Tech-Assesment
Repositorio hecho para la resolución de la prueba técnica de Software Developer de OmnesIA. 

Aqui voy a documentar todo el proceso de la resolucion de la prueba. 

El inicio estoy mirando como hacer una CLI en python desde cero, para ello estoy usando este vídeo: https://www.youtube.com/watch?v=7yJbMfQMvRQ

La primera decisión que he tomado es: si el CLI va a interactuar con APIs web o servicios basados en JavaScript, Node.js es una elección natural. Si la tarea es más de procesamiento de datos, automatización de sistemas o integración con modelos de IA, Python suele ser más eficiente. Por eso he elegido Python. 

Arranque (Powershell Windows): 

1/ Crear entorno de desarrollo:
    python -m venv env
2/ Activamos el entorno: 
    .\env\Scripts\Activate.ps1
3/ instalamos dependencia externa click para la CLI: 
    pip install click


Para ejecutar comandos del CLI: 
 python main.py ... (sustituir ... por el nombre del comando, ver en python main.py --help)

El primer paso era añadir los archivos de la carpeta inbox al proyecto para poder procesarlos, pero con esto ha surgido un problema, no poder usar bases de datos. Por ello he elegido 

Esta ha sido mi primera idea: 
La idea para clasificar los documentos y organizar los archivos por cliente y expediente es que un modelo de IA lea el campo cliente de todos los documentos de la carpeta inbox y por cada cliente nuevo que encuentre cree una carpeta con su nombre y se asigna el archivo a la carpeta, si el cliente ya tiene carpeta simplemente se asigna a la carpeta ya creada anteriormente. Posteriormente otro modelo leerá los documentos de cada carpeta cliente y hará lo mismo que antes pero esta vez leyendo MRn, creando una carpeta llamada MRN: ... y asignando esos archivos a la carpeta correspondiente. Y por último se repetirá el proceso pero leyendo el tipo, dentro de cada cliente y cada MRN pero esta vez lo que se hará es cambiar el nombre a los archivos de cada MRN y este pasará a ser el tipo. 

También habia pensado en generar el informe mientras se colocan los docuentos en sus respectivas carpetas 


Después he pensado que este proceso puede ser algo tedioso y complicado para un modelo IA pequeño de bajo coste, al tener que ser un proceso gratuito y eso podría dar algo de inconsistencia al proyecto. Por eso se me ha ocurrido lo siguiente: 
Hacerlo con una función interna de python. La idea es recorrer los .md con pathlib ..... (desarrollar proceso)

Para probar que funciona bien la clasificación por clientes lo que hice fue crear un comando en CLI y ver que todo se imprimía bien por pantalla en la terminal. Al ejecutar la prueba la primera vez me salta el aviso:
        Revisa el campo CLIENTE en notas_reunion.txt.
        Revisa el campo CLIENTE en vacio.txt.
Esto se debe a que el campo CLLIENTE en estos archivos no existe, así que tengo que cambiar la funcion de clasificación para meterlos en una carpeta llamada incidencias y que al ejecutar el comando salga todo clasificado aunque este campo no salga en estos documentos. Para ello añado esto en la funcion de clasificación: 
        
        if not cliente or cliente == ".." or Path(cliente).name != cliente:
            incidencias = salida / "incidencias"  # Construye clientes/incidencias.
            incidencias.mkdir(parents=True, exist_ok=True)  # Crea o reutiliza la carpeta.
            move(documento, incidencias)  # Mueve la ficha y conserva su nombre.
            print(f"Revisa {documento.name} en {incidencias}.")  # Indica dónde revisarla.
            continue  # Pasa al siguiente archivo.

Con la primera configuracion que he hecho me he dado cuenta tambien que si ponia move(documento, carpeta) la carpeta inbox se quedaba vacía al moverse todo a clientes y eso no permitía hacer varias pruebas, es decir ejecutar varias veces el comando para que se vea que lo haga bien todas. Asi que he quitado esa linea de codigo de la funcion y he añadido un comando para borrar la carpeta clientes que se crea y asi poder volver a crearla

Todo se ejecuta desde la raiz del directorio. Comentar también que valoré la posibilidad de escribir todas las clasificaciones en el mismo archivo .py pero consideré que era más limpio hacerlo de esta forma

Al hacer la clasificacion de clientes me he dado cuenta de que no todos los archivos de inbox son txt, así que añado a la función también la posibilidad de que sea .tmp . Para ello paso de esto:  for documento in sorted(origen.glob("*.txt")): 
A esto:     for documento in sorted(list(origen.glob("*.txt")) + list(origen.glob("*.tmp"))):  # Junta y ordena los archivos.
Se usa list por que reune los resultados, para que despues + pueda juntar las dos listas 

En la clasificacion de MRN ya no se usa copy2 sino move ya que no pasa nada por mover el documento a la subcarpeta. La cosa es antes de cada ejecucion borrar la carpeta clientes y volver a crearla de forma consistente 

Al observar los nombres de cada archivo de inbox he vsito que la mayoria empezaba por el tipo seguido de su expediente, por lo que en un inicio he valorado dejar ese nombre tal cual en el docuento al ser ya identificativo. Pero tras seguir mirando he observado que no siempre era así, al empezar algunos por FRA sin ser estas siglas identificativas de ningún tipo de documento con el que estamos trabajando. Esto me ha llevado a realizar un paso mas en la organizacion y clasificacion de ficheros, leer el campo TIPO dentro de cada documento y asignarle como nombre ese mismo campo para tenerlos todos bajo un mismo criterio y organizados de forma clara, esto nos facilita también la construccion del informe que también se nos solicita. Al probar la función nombre_tipo salia un error ya que habia documentos dentro de un mismo expediente que eran del mismo tipo, en un caso era que se habian corregido los bultos así que he tomado la decisión de guardar ambos y si coinciden en nombre guardar un (1) detrás del nombre, si el (1) estáocupado añadir un (2) y así sucesivamente. Es verdad que esto no representa cual de los dos es el documento correcto asi que queda pendiente pensar una posibilidad mejor. 

A la hora de realizar el informe, al pensar como podria hacerlo se me ocurrieron dos posibilidades. Una era hacerlo directamente con python, usando solamente print, o hacerlo con import json, de manera que se creen los datos de forma estructurada. Tras valorar ambas y ver que eran correctas pensé que aunque pudiese ser un poco más tedioso lo más óptimo para el caso que estamos evaluando sería tener los datos estructurados, ya que pensando más alla del enunciado del caso, considero que este informe no sería el fin de la cadena de estos documentos y por tanto, no sería tan útil tener simplemente un texto plano que se imprima por pantalla. Creo que sería mucho más útil tenerlo estructurado ya que esto ofrece muchas posibilidades para trabajar con el informe posteriormente, pasándoselo a un modelo IA, a una página web o cualquier otra opción, tener la información guardada de forma pura y ordenada nos permite todo esto y luego yo en la CLI elegir como se muestra. También nos ofrece posibilidades como load json() para guardar el informe por si cambia. El problema es que es poco legible por CLI, un json es más tedioso de ver y entender. Así que quiero imprimirlo en la CLI como texto normal. Al intentar hacer esto me ha surgido el problema que quizás el informe sea demasiado largo para mostrarse directamente en la CLI, así que he considerado que la mejor opción sería intentar elaborar un json y d¡tambien un .txt. PAra ello he intentado que en la misma ejecución se genere el json y el txt con el siguiente bloque de código al final de la función que se encarga de generar el informe: 

    with open("informe.json", "w", encoding="utf-8") as archivo_json:  # Abre el JSON para escribir.
        json.dump(informe, archivo_json, indent=4, ensure_ascii=False)  # Guarda el diccionario.

    texto = "Informe de clasificación\n\n"  # Prepara el título del informe.
    for campo, valor in informe.items():  # Recorre todos los datos del diccionario.
        etiqueta = campo.replace("_", " ").capitalize()  # Convierte fichas_en_inbox en Fichas en inbox.
        texto += f"{etiqueta}: {valor}\n"  # Añade una línea por cada dato.

    with open("informe.txt", "w", encoding="utf-8") as archivo_txt:  # Abre el TXT para escribir.
        archivo_txt.write(texto)  # Guarda el informe legible.

    return texto  # Devuelve el texto para que main.py pueda mostrarlo.


Recorrer las subcarpetas de MRN de cada cliente e imprimir el nombre de cada una de ellas en un campo MRN del informe, por ejemplo MRN: XXXX, luego aprovechar e imprimir en un campo Cliente debajo de cada MRN el CLiente de cada MRN, aprovecghando que eso será leer el nombre de la carpeta en la que estan las carpetas de los MRN, y luego entrar dentro de cada MRN y observar los ficheros que hay, ahi leyendo el nombre, si hay 3 ficheros con unos nombres determinados, el expediente estará completo, entonces, debajo de MRN y Cliente aparecerá un campo Estado, que diga si está completo si contiene esos ttres ficheros que busco o incompleto si falta alguno, debajo de ese Estado, un campo que diga Documentos Encontrados, imprimiendo el nombre de los ficheros de dentro de esa carpeta y otro de documentos ausentes con los que faltan.

La estructura del informe será la siguiente:
    MRN:
    Cliente:
    Documentos encontrados: 
    Documentos ausentes:
    Estado:

De esta forma estado se completa con un if sobre documentos encontrados y documentos ausentes tambien, de forma que no haga falta volveer a leer los nombres de los archivos

La primera estructura que habia pensado era:
    Cliente:
    MRN:
    Estado:
    Documentos encontrados: 
    Documentos ausentes:

Pero no era tan  óptima.


Para elaborar los tests he comenzado con informe_test.py, para testar las funcionalidades de informe. Lo primero que hice fue añadir las bibliotecas necesarias para poder llevar a cabo los test y posteriormente construí las pruebas de la funcion detectar_problema, pasandole diferentes archivos temporales, para comprobar que todas las salidas eran las correctas. Dentro de estas pruebas también me interesaba probar la funcion de generar_informe, pasando tambien archivos temporales para ver como respondia. Lo primero que hice fue probar que funcionaba bien lo de documentos encontrados, ausentes, estado, mrn y cliente. 




Indice: 
1/ Introducción 
2/ Instrucciones de arranque
3/ Comandos CLI
4/ Documentación del proceso de pensamiento y decisiones tomadas


1/ Introducción:

Este repositorio ha sido creado con la misión de resolver el caso de la prueba técnica para el puesto de Software Developer de OmnesIA. En esta prueba se nos pide desarrollar una aplicación de línea de comandos que procese el contenido de un directorio inbox/, que contiene distintos documentos. Los objetivos que se nos plantean para la CLI son: 
    . Clasificar los documentos. 
    . Organizar los archivos por cliente y expediente.
    . Generar un informe con el estado de los expedientes.
    . Detectar y reportar documentos que no puedan procesarse.
    . Poder ejecutarse varias veces sin producir resultados inconsistentes.

En el apartado de documentación del proceso de pensamiento y decisiones tomadas se desarrolla cómo se ha logrado cumplir cada uno de los objetivos. 


2/ Instrucciones de arranque: 

En esta sección se comentan los comandos necesarios para llevar a cabo la puesta a punto del proyecto en un entorno Windows (los comandos están escritos para la PowerShell).

1/ Clonar el repositorio 
    git clone https://github.com/cesarrodriguezmiranda/Omesia-Tech-Assesment.git

2/ Desde la raiz del proyecto activamos un entorno virtual
    .\env\Scripts\Activate.ps1

3/ Instalamos la dependencia externa CLick para la CLI (su uso está justificado en la sección 4)
    pip install click 

Una vez realizados estos pasos ya estamos listos para trabajar con el proyecto y ejecutar cada comando de la CLI desarrollada. 


3/ Comandos CLI 

En esta sección se redactan los comandos desarrollados para la CLI y sus funciones. Dentro de los comandos que podemos ejecutar en la CLI encontramos: 

    . Organización y clasificación de documentos: 
        python main.py clientes 
    Lleva a cabo la organización de los archivos por cliente y expediente, además de la clasificación de cada archivo según su tipo. Al ejecutarlo se muestra en la terminal un árbol con el desglose de carpetas, siguiendo esta estructura: 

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
    
    . Borrado de la carpeta clientes:
        python main.py borrar-clientes
    Si todavía no se ha creado la carpeta clientes salta el siguiente aviso: 
    Todavía no existe la carpeta clientes/

    . Generación del informe: 
        python main.py informe 
    Aviso: Se necesita ejecutar primero el comando clientes. Si no se ha ejecutado el comando clientes se mostrará lo siguiente por pantalla: 
        Todavía no existe la carpeta clientes/
    Genera el informe que debe incluir el programa, se genera tanto una archivo informe.json como un archivo informe.txt en la raiz del proyecto. En la terminal se muestra por pantalla el contenido de informe.txt, con los siguientes campos para cada expediente: 
        MRN: 
        Cliente: 
        Documentos encontrados:
        Documentos ausentes:
        Estado: 
    Al final del informe se desarrollan las incidencias, con la siguiente estructura para cada una: 
        Fichero: 
        Problema detectado:
        Decisión adoptada: 
    El archivo informe.json tendrá las mismas estructuras.

    . Borrado de los informes: 
        python main.py borrar-informe
    Si todavía no se han generado los informes muestra las siguientes lineas por pantalla:
        No se encontró el archivo informe.json.
        No se encontró el archivo informe.txt.
    Si se existe uno de los informes y el otro no, mostrará el nombre del archivo que si existe como borrado y el que no existe como no encontrado. De la siguiente forma: 
        No se encontró el archivo informe.json.
        informe.txt borrado.
    Si existen ambos informes, se mostrará el siguiente mensaje: 
        informe.json borrado.
        informe.txt borrado.
 
 4/ Documentación del proceso de pensamiento y decisiones tomadas. 

 En esta sección se documenta el proceso de pensamiento, el desarrollo de la idea y las principales decisiones tomadas para la resolucion del caso propuesto. 

 El inicio del proceso fue comprender el enunciado y la carpeta inbox que había recibido. Fui abriendo los diferentes ficheros, entendiendo lo que contenían y lo que tenía que hacer con ellos. Una vez entendido todo comencé a trabajar en el repositorio. 

 La primera decisión que debía tomar era que lenguaje de programación utilizar, me decanté por Python, al ser el lenguaje con el que he estado trabajando en otros proyectos y con el que mejor me desenvuelvo. Luego comencé a construir la CLI, tras documentarme sobre las posibilidades que tenía para construirla encontré dos opciones, hacerla con argparse o hacerla con click. La ventaja de argparse es que es una librería nativa de Python, sin embargo, click aporta una mejor lectura de código al usar decoradores, esto nos simplifica mucho a la hora de leer la función de cada comando ya que aparece todo junto, sin tener que buscar en otra parte del archivo dónde se configuró el parser, que es lo que nos pasaría si usasemos argparse. 

 Añadí la carpeta inbox al repositorio para procesar sus documentos, al no poder usar bases de datos busqúe la forma de hacerlo procesando los datos directamente de la carpeta. Mi primera idea consistía en hacerlo con agentes de IA coordinados que leyesen cada campo de los documentos txt. Esta idea la descarté rápidamente ya que uno de los requisitos que se marcaban en el enunciado es que la aplicación debía poder ejecutarse varias veces sin producir resultados inconsistentes, además de que podría llegar a ser un proceso lento si lo hacemos de esa forma y eso no nos interesa. Para evitar enfrentarnos a inconsistencias busqué si había alguna opción priorizando no usar herramientas externas, ahí encontré la opción de hacerlo con pathlib, una librería nativa de python hecha para recorrer archivos y carpetas, aproveché este recurso para construir mi idea, que consiste en lo siguiente. Realizar tres clasificaciones diferentes, recorriendo cada archivo y extrayendo su texto. La primera clasificación es por el campo CLIENTE, aquí se crea la carpeta de salida de los archivos y una carpeta con el nombre de cada cliente que se recorre, que se llamará clientes. Se crea una copia de cada archivo que se recorre (para no perder los datos en crudo de los que disponemos) y se mete en su carpeta correspondiente. Al hacer la clasificacion de clientes me he dado cuenta de que no todos los archivos de inbox son txt, así que añado a la función también la posibilidad de que sea .tmp que era el otro tipo que contenía inbox.
Posteriormente, se realiza una clasificacion por MRN siguiendo un proceso similar a lo que hemos hecho con los clientes. En este caso, aprovechando que ya están clasificados por clientes, se crean subcarpetas según el número que aparece en el MRN de cada fichero y se mueven los ficheros a sus subcarpetas correspondientes. Al observar los nombres de cada archivo de inbox he vsito que la mayoria empezaba por el tipo seguido de su número de expediente, por lo que en un inicio he valorado dejar ese nombre tal cual en el documento al ser ya identificativo, esta opción la descarté porque no siempre era así, al empezar algunos por FRA sin ser estas siglas identificativas de ningún tipo de documento con el que estamos trabajando. Esto me ha llevado a realizar un paso mas en la organizacion y clasificacion de ficheros, leer el campo TIPO dentro de cada documento y asignarle como nombre ese mismo campo para tenerlos todos bajo un mismo criterio y organizados de forma clara, esto nos facilita también la construccion del informe que también se nos solicita, una de las razones por las que he seguido esta organización en carpetas y subcarpetas. Al probar la función encargada de la clasificación por tipos salia un error indcando que ya habia documentos dentro de un mismo expediente que eran del mismo tipo, en un caso era que se habian corregido los bultos así que he tomado la decisión de guardar ambos y si coinciden en nombre guardar un (1) detrás del nombre, si el (1) está ocupado añadir un (2) y así sucesivamente. Es verdad que esto no representa cual de los dos es el documento correcto, por lo que quedaría pendiente de una revisión manual el comprobar las diferencias de los documentos coincidentes y seleccionar el correcto, la propuesta de esta solución es un identificador que llame la atención del encargado de estos documentos. 
Para probar que funciona bien la clasificación por clientes lo que hice fue crear un comando en CLI y ver que todo se imprimía bien por pantalla en la terminal. Al ejecutar la prueba la primera vez me salta el aviso:
        Revisa el campo CLIENTE en notas_reunion.txt.
        Revisa el campo CLIENTE en vacio.txt.
Esto se debe a que el campo CLIENTE en estos archivos no existe, así que tengo que cambiar la funcion de clasificación para meterlos en una carpeta llamada incidencias, aporovechando también que se nos solicita su aparición en el informe, y que al ejecutar el comando salga todo clasificado aunque este campo no salga en estos documentos. La funcionalidad de mandar el archivo a la carpeta incidencias se añade también a la clasificación por MRN y TIPO, ya que también pueden faltar estos campos independientemente de que existan o no los otros. 

A la hora de realizar el informe, al pensar como podria hacerlo se me ocurrieron dos posibilidades. Una era hacerlo directamente con python, usando solamente print, o hacerlo con import json, de manera que se creen los datos de forma estructurada. Tras valorar ambas y ver que eran correctas pensé que aunque pudiese ser un poco más tedioso lo más óptimo para el caso que estamos evaluando sería tener los datos estructurados, ya que pensando más alla del enunciado del caso, considero que este informe no sería el fin de la cadena de estos documentos y por tanto, no sería tan útil tener simplemente un texto plano que se imprima por pantalla. Creo que sería mucho más útil tenerlo estructurado ya que esto ofrece muchas posibilidades para trabajar con el informe posteriormente, pasándoselo a un modelo IA, a una página web o cualquier otra opción, tener la información guardada de forma pura y ordenada nos permite todo esto. El problema es que es poco legible por CLI, un json es más tedioso de ver y entender y quería imprimirlo en la CLI como texto normal, así que he considerado que la mejor opción sería elaborar un json y tambien un .txt. Tras valorar la viabilidad de generar ambos ficheros y observar que era posible, mi propuesta ha sido que en la misma ejecución del se genere el json y el txt, mostrando por pantalla en la terminal el archivo informe.txt y guardando tanto el txt como el json en la raiz del proyecto. 
Para generar el informe se me ocurrió lo siguiente, aprovechando la clasificación hecha anteriormente habiendo extraido los datos de cliente y MRN a nombres de carpetas. La idea consiste en recorrer las subcarpetas de MRN de cada cliente e imprimir el nombre de cada una de ellas en un campo MRN del informe, por ejemplo MRN: XXXX, luego aprovechar e imprimir en un campo Cliente debajo de cada MRN el CLiente de cada MRN, aprovecghando que eso será leer el nombre de la carpeta en la que estan las carpetas de los MRN, y luego entrar dentro de cada MRN y observar los ficheros que hay ahí, leyendo de nuevo el nombre, pero esta vez de cada fochero, ya que de esa manera sabremos si el expediente contiene el DUA, el FACTURA y el PACKING para considerarlo como completo, o si falta alguno de estos para considerarlo incompleto, también pueden aparecer el TRANSPORTE y el CERTORIGEN, pero estos son opcionales. Para reflejar si está completo, si falta alguno, debajo de ese Estado, aparecerá un campo que diga documentos encontrados, imprimiendo el nombre de los ficheros de dentro de esa carpeta y otro de documentos ausentes con los que faltan. Al final del informe se añaden las incidencias, con los campos fichero, indicando el nombre del archivo con problemas, problema detectado, existiendo 4 tipos de problemas, documento no compatible, para archivos que no sean txt, documento completaente vacío, para archivos que no contengan texto, campos insuficientes para la clasificación, para documentos a los que les falte uno o varios de los campos requeridos para la clasificación (CLIENTE, MRN y TIPO), aunque no existía ninguno en la carpeta inbox lo he añadido considerando que era otro de los problemas que podían aparecer y finalmente contenido erróneo, para archivos que contengan texto, pero no sea relacionado con lo esperado. El campo decisión adoptada imprime la línea "Revisar manualmente {fichero.name} en la carpeta incidencias dentro de clientes.", ya que he considerado que esos archivos antes de tomar cualquier acción con ellos deberían de ser revisados por algún empleado. Al pensar como abordar estos campos del informe pense en otras dos opciones para hacerlo, la primera consistía en fijar en problema detectado error al procesar el archivo y en decision adoptada revisar manualmente, esta opcion fue descartada porque la consideré demasiado genérica. La segunda opción consistía en entrar yo en cada archivo de error y asignar a cada archivo su problema, pero esto lo consideré demasiado cerrado al caso que estamos planteando. 
Como para realizar el informe nos aprovechamos de la clasificación por carpetas, necesitamos que en la CLI se ejecute primero el comando clientes para generar la estructura por carpetas y ya luego generar el informe.
Los tests se encargan de probar las funciones y posibilidades de cada función de clasificación, del informe, probando los distintos tipos de problemas detectados, decisiones temporales, documentos encontrados, documentos ausentes y también los comandos de la CLI, probando que todo se muestra bien por pantalla. Para ejecutar los tests, los que requieren de carpetas y archivos se crean temporales, para no ensuciar el proyecto. Para ejecutarlos se hace con los siguientes comandos: 
 . Tests del proyecto todos a la vez 
python -m unittest discover -s tests -p "*_test.py" -v
 . Test clasificacion 
python -m unittest discover -s tests -p "clasificacion_test.py" -v
 . Test informe 
python -m unittest discover -s tests -p "informe_test.py" -v  
 . Test CLI 
 python -m unittest discover -s tests -p "cli_test.py" -v