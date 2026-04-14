# Sistema de Registros en Consola — Python

## Descripción

Sistema de gestión de registros desarrollado en Python puro, con arquitectura modular por capas. Permite crear, listar, buscar, editar y eliminar registros desde un menú interactivo en consola. Los datos se persisten automáticamente en un archivo JSON y el sistema incluye generación de datos falsos con Faker.

## Características principales

- CRUD completo: crear, listar, buscar, editar y eliminar registros
- Persistencia real en archivo JSON — los datos no se pierden al cerrar el programa
- Menú interactivo en consola con colores usando colorama
- Validaciones de todos los campos: ID, nombre, email y edad
- Generación de registros falsos con datos colombianos usando Faker
- Función flexible con `*args` y `**kwargs`
- 52 pruebas automáticas con pytest
- Type hints y docstrings en todas las funciones
- Manejo de errores consistente con try-except en toda la aplicación

---

## Instalación

### Requisitos previos

- Python 3.8 o superior
- pip

### Pasos

**1. Clona o descarga el proyecto**

```
git clone <url-del-repositorio>
cd "Taller final/src"
```

**2. Instala las dependencias**

```
pip install -r requirements.txt
```

Si estás en Linux y aparece error de entorno:

```
pip install -r requirements.txt --break-system-packages
```

---

## Ejecución

Ubícate dentro de la carpeta `src/` y ejecuta:

```
cd "Taller final/src"
python main.py
```

Verás el menú con las siguientes opciones:

```
╔══════════════════════════════════╗
║     SISTEMA DE REGISTROS         ║
╚══════════════════════════════════╝
  1. Crear registro
  2. Listar registros
  3. Buscar registro
  4. Editar registro
  5. Eliminar registro
  6. Generar registros falsos (Faker)
  7. Salir
```

### Ejecutar pruebas

```
cd "Taller final/src"
python -m pytest tests/ -v
```

Resultado esperado: **52 pruebas pasadas**

---

## Arquitectura del proyecto

```
TALLER FINAL/
├── src/
│   ├── validate.py          # Módulo 1 — Validaciones de campos
│   ├── file.py              # Módulo 2 — Persistencia en JSON
│   ├── service.py           # Módulo 3 — Lógica CRUD completa
│   ├── menu.py              # Módulo 4 — Menú interactivo con colorama
│   ├── integration.py       # Módulo 5 — Faker + *args/**kwargs
│   ├── main.py              # Punto de entrada del programa
│   ├── conftest.py          # Configuración de pytest
│   ├── data/
│   │   └── registros.json   # Base de datos (se crea automáticamente)
│   └── tests/
│       ├── __init__.py
│       ├── test_validate.py     # Pruebas de validaciones
│       ├── test_service.py      # Pruebas del CRUD
│       └── test_integration.py  # Pruebas de *args/**kwargs y Faker
├── requirements.txt
├── README.md
└── .gitignore
```

### Descripción de cada módulo

| Archivo | Responsabilidad |
|---|---|
| `validate.py` | Valida ID, nombre, email y edad. No guarda ni imprime nada |
| `file.py` | Lee y escribe el archivo JSON. Maneja errores de lectura/escritura |
| `service.py` | Contiene toda la lógica CRUD. Usa validate.py y file.py |
| `integration.py` | Genera datos falsos con Faker. Demuestra `*args` y `**kwargs` |
| `menu.py` | Menú interactivo con colorama. Solo pide datos y llama a service.py |
| `main.py` | Punto de entrada. Llama a `ejecutar_menu()` |

---

## Dependencias

| Librería | Versión | Uso |
|---|---|---|
| colorama | 0.4.6 | Colores en la consola |
| faker | 37.1.0 | Generación de registros falsos |
| pytest | 9.0.3 | Ejecución de pruebas automáticas |

---

## Screenshots

### Menú principal
![Menu principal](src/assets/menu.png)

### Pruebas automáticas — 52 passed
![Pruebas pasadas](/src/assets/pruebas.png)

---

## Autor

| Campo | Dato |
|---|---|
| **Nombre** | Jerson Vega |
| **Institución** | Centro de Servicios y Gestión Empresarial |
| **Ficha** | 3406211 |
| **Año** | 2025 |