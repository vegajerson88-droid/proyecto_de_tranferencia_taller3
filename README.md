# Sistema de Registros — Python

Proyecto modular de gestión de registros con CRUD completo, persistencia en JSON y menú interactivo en consola.

## Requisitos

- Python 3.8 o superior
- pip

## Instalación de dependencias

Abre una terminal en la carpeta del proyecto y ejecuta:

```
pip install -r requirements.txt
```

## Cómo correr el programa

```
python main.py
```

## Estructura del proyecto

```
mi_proyecto/
├── validate.py       # Validaciones de campos
├── file.py           # Lectura y escritura del archivo JSON
├── service.py        # Lógica CRUD completa
├── integration.py    # Faker + *args/**kwargs
├── menu.py           # Menú interactivo con colorama
├── main.py           # Punto de entrada
├── requirements.txt  # Dependencias
└── data/
    └── registros.json  # Base de datos (se crea automáticamente)
```

## Dependencias

| Librería   | Uso |
|------------|-----|
| colorama   | Colores en la consola |
| faker      | Generación de registros falsos |