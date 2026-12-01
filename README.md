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


Para ejecutar comandos del CLI: 
 python main.py ... (sustituir ... por el nombre del comando, ver en python main.py --help)

El primer paso era añadir los archivos de la carpeta inbox al proyecto para poder procesarlos, pero con esto ha surgido un problema, no poder usar bases de datos. Por ello he elegido 

Esta ha sido mi primera idea: 
La idea para clasificar los documentos y organizar los archivos por cliente y expediente es que un modelo de IA lea el campo cliente de todos los documentos de la carpeta inbox y por cada cliente nuevo que encuentre cree una carpeta con su nombre y se asigna el archivo a la carpeta, si el cliente ya tiene carpeta simplemente se asigna a la carpeta ya creada anteriormente. Posteriormente otro modelo leerá los documentos de cada carpeta cliente y hará lo mismo que antes pero esta vez leyendo MRn, creando una carpeta llamada MRN: ... y asignando esos archivos a la carpeta correspondiente. Y por último se repetirá el proceso pero leyendo el tipo, dentro de cada cliente y cada MRN pero esta vez lo que se hará es cambiar el nombre a los archivos de cada MRN y este pasará a ser el tipo. 

También habia pensado en generar el informe mientras se colocan los docuentos en sus respectivas carpetas 


Después he pensado que este proceso puede ser algo tedioso y complicado para un modelo IA pequeño de bajo coste, al tener que ser un proceso gratuito y eso podría dar algo de inconsistencia al proyecto. Por eso se me ha ocurrido lo siguiente: 
Hacerlo con una función interna de python. La idea es recorrer los .md con pathlib ..... (desarrollar proceso)

Para probar que funciona bien la clasificación por clientes lo que hice fue crear un comando en CLI y ver que todo se imprimía bien por pantalla en la terminal. 