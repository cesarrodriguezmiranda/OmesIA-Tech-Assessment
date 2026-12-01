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