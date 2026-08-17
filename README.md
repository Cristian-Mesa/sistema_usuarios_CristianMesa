# Sistema Modular de Gestión de Usuarios

Proyecto integrador de la Clase 6 sobre Python avanzado, entornos virtuales, gestión de dependencias, variables de entorno y modularización.

## Descripción

Aplicación de consola desarrollada en Python que permite registrar, listar y buscar usuarios. El proyecto está organizado de forma modular, separando la lógica de negocio, las validaciones y la configuración en distintos paquetes.

## Requisitos

- Python instalado en el equipo
- Git para el control de versiones
- Una terminal de comandos

## Estructura del proyecto

```
sistema_usuarios/
├── app/
│   ├── __init__.py
│   ├── usuarios/
│   │   ├── __init__.py
│   │   ├── gestor.py
│   │   └── validaciones.py
│   └── config/
│       ├── __init__.py
│       └── settings.py
├── .env
├── .env.example
├── main.py
├── requirements.txt
└── README.md
```

## Cómo crear el entorno virtual

Desde la raíz del proyecto ejecutar:

```
python -m venv venv
```

Esto crea la carpeta venv con un entorno de Python aislado para el proyecto.

## Cómo activar el entorno virtual

En Windows:

```
venv\Scripts\activate
```

En Linux o Mac:

```
source venv/bin/activate
```

Cuando el entorno está activo, el nombre venv aparece al inicio de la línea de la terminal.

**Captura de pantalla:** terminal mostrando el entorno virtual creado y activado.

![Entorno virtual creado y activado](image.png)

## Cómo instalar las dependencias

Con el entorno virtual activo, instalar las dependencias del proyecto:

```
pip install -r requirements.txt
```

La dependencia principal del proyecto es python-dotenv, usada para leer las variables de entorno.

**Captura de pantalla:** terminal mostrando la instalación de las dependencias.

![Instalación de dependencias](image-1.png)

## Variables de entorno

El proyecto usa un archivo .env para guardar la configuración de la aplicación. Este archivo no se sube al repositorio, por eso se incluye un archivo .env.example como referencia.

Las variables usadas son:

```
APP_NAME=SistemaUsuarios
APP_VERSION=1.0
ADMIN_USER=admin
```

Antes de ejecutar el proyecto, se debe crear un archivo .env en la raíz copiando el contenido de .env.example y ajustando los valores según sea necesario.

Estas variables se cargan mediante la librería python-dotenv y se leen en el archivo settings.py usando os.getenv, con valores por defecto en caso de que no estén definidas.

**Captura de pantalla:** contenido del archivo .env mostrando las variables configuradas.

![Variables de entorno](image-3.png)

## Cómo ejecutar el proyecto

Con el entorno virtual activo y las dependencias instaladas, ejecutar:

```
python main.py
```

Esto abre un menú en consola con las siguientes opciones:

1. Registrar nuevo usuario
2. Listar todos los usuarios
3. Buscar usuario por nombre
4. Salir

**Captura de pantalla:** terminal mostrando el sistema en ejecución, con el registro y el listado de un usuario de prueba.

![Sistema en ejecución](image-2.png)

## Explicación de módulos y paquetes

El proyecto está dividido en paquetes según su responsabilidad:

**app/config** contiene el módulo settings.py, encargado únicamente de cargar y exponer las variables de entorno de la aplicación.

**app/usuarios** contiene dos módulos:

- gestor.py, que maneja el registro, el listado y la búsqueda de usuarios
- validaciones.py, que se encarga de validar el nombre y la edad ingresados por el usuario

Cada carpeta cuenta con un archivo __init__.py que permite tratarla como un paquete de Python, lo que hace posible importar sus módulos desde main.py de forma organizada, por ejemplo:

```
from app.config.settings import APP_NAME
from app.usuarios.gestor import registrar_usuario
```

Separar el proyecto de esta forma permite que cada archivo tenga una única responsabilidad, facilita encontrar y corregir errores, y hace que el código se pueda reutilizar o extender sin afectar las demás partes del sistema.

## Ventajas de usar entornos virtuales

Usar un entorno virtual permite instalar las dependencias del proyecto de forma aislada, sin afectar otras instalaciones de Python en el equipo. Esto evita conflictos de versiones entre distintos proyectos y facilita que cualquier persona pueda replicar el mismo entorno de trabajo instalando únicamente lo que indica requirements.txt.

## Manejo de errores

El sistema valida los datos ingresados por el usuario y controla los errores mediante excepciones. Si el nombre está vacío o la edad no es un número válido dentro de un rango lógico, el programa muestra un mensaje de error claro en lugar de detenerse.

## Repositorio

https://github.com/Cristian-Mesa/sistema_usuarios_CristianMesa.git

## Autor

Cristian Yesid Mesa Giraldo 
