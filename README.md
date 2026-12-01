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

Todo se ejecuta desde la raiz del directorio 

Al hacer la clasificacion de clientes me he dado cuenta de que no todos los archivos de inbox son txt, así que añado a la función también la posibilidad de que sea .tmp . Para ello paso de esto:  for documento in sorted(origen.glob("*.txt")): 
A esto:     for documento in sorted(list(origen.glob("*.txt")) + list(origen.glob("*.tmp"))):  # Junta y ordena los archivos.
Se usa list por que reune los resultados, para que despues + pueda juntar las dos listas 

En la clasificacion de MRN ya no se usa copy2 sino move ya que no pasa nada por mover el documento a la subcarpeta. La cosa es antes de cada ejecucion borrar la carpeta clientes y volver a crearla de forma consistente 

(Al observar los nombres de cada archivo de inbox he vsito que la mayoria empezaba por el tipo seguido de su expediente, por lo que en un inicio he valorado dejar ese nombre tal cual en el docuento al ser ya identificativo. Pero tras seguir mirando he observado que no siempre era así, al empezar algunos por FRA sin ser estas siglas identificativas de ningún tipo de documento con el que estamos trabajando. Esto me ha llevado a realizar un paso mas en la organizacion y clasificacion de ficheros, leer el campo TIPO dentro de cada documento y asignarle como nombre ese mismo campo para tenerlos todos bajo un mismo criterio y organizados de forma clara, esto nos facilita también la construccion del informe que también se nos solicita. Al probar la función nombre_tipo salia un error ya que habia documentos dentro de un mismo expediente que eran del mismo tipo, en un caso era que se habian corregido los bultos así que he tomado la decisión de guardar ambos y si coinciden en nombre guardar un (1) detrás del nombre, si el (1) estáocupado añadir un (2) y así sucesivamente. Es verdad que esto no representa cual de los dos es el documento correcto asi que queda pendiente pensar una posibilidad mejor ) Tras consultarlo con Ismael esto no se puede hacer así 