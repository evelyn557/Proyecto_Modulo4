# Gestor Inteligente de Clientes (GIC)

Sistema integral de gestión de clientes desarrollado en Python bajo el paradigma de **Programación Orientada a Objetos (POO)**. Este software permite la administración escalable, segura y estructurada de registros de clientes, diferenciando entre perfiles regulares, premium y corporativos, además de garantizar la persistencia de datos y un registro detallado de auditoría (logs).

---

## Características Principales

- **Modelo de Clases Jerárquico**: Aplicación estricta de herencia, polimorfismo y encapsulación.
- **Tipos de Clientes**: Soporte especializado para:
  - `ClienteRegular` (con control de puntos acumulados).
  - `ClientePremium` (con nivel de membresía y porcentaje de descuento).
  - `ClienteCorporativo` (con razón social de empresa y límite de crédito).
- **Validaciones Avanzadas**: Verificación estricta de campos obligatorios, formatos de correo electrónico y datos numéricos mediante control robusto de excepciones (`ValueError`).
- **Persistencia de Datos**: Exportación e importación de registros en formatos estructurados (`.csv` delimitado por punto y coma y `.txt`).
- **Registro de Actividad (Auditoría)**: Generación automática de logs (`actividad.txt`) con marca de tiempo para cada operación realizada (creación, edición, búsqueda y eliminación).

---

## Estructura del Proyecto

```text
PROYECTO MÓDULO 4/
│
├── Cliente.py            # Contiene la superclase Cliente y sus subclases especializadas
├── GestorClientes.py     # Lógica central del gestor, persistencia y sistema de logs
├── test_gestor.py        # Suite de pruebas unitarias (unittest)
├── README.md             # Documentación técnica y guía de uso
├── documentacion_poo.md  # Documento técnico detallado sobre la implementación de POO y UML
└── actividad.txt         # Registro de auditoría generado en tiempo de ejecución
```

---

## Guía de Instalación y Ejecución

1. **Requisitos previos**:
   - Tener instalado Python 3.8 o superior.

2. **Ejecución del Sistema**:
   Asegúrate de tener los archivos `Cliente.py` y `GestorClientes.py` en el mismo directorio. Ejecuta el archivo principal del gestor para correr las pruebas integradas por defecto:
   ```bash
   python GestorClientes.py
   ```

   ### Evidencia de Ejecución del Sistema
![Ejecución del Sistema](https://github.com/user-attachments/assets/2315e825-5396-4211-a85d-b92cdff10b7c)

3. **Ejecución de Pruebas Unitarias**:
   Para verificar el correcto funcionamiento del sistema y la validación de errores:
   ```bash
   python -m unittest test_gestor.py
   ```
   
   ### Evidencia de Pruebas Unitarias
![Ejecución de pruebas unitarias](https://github.com/user-attachments/assets/f2ccc363-1052-4e44-9a0a-85901ee9a038)


   # Documentación Técnica: Paradigma de Orientación a Objetos (POO) y Modelo UML
**Proyecto: Gestor Inteligente de Clientes (GIC)**
**Empresa Solicitante:** SolutionTech

---

## 1. Introducción a la POO en Sistemas Escalables

La Programación Orientada a Objetos (POO) es un paradigma fundamental para el desarrollo de software empresarial moderno. En SolutionTech, la transición de una administración manual de clientes hacia una arquitectura basada en POO aporta los siguientes beneficios críticos:

- **Modularidad:** El código se divide lógicamente en entidades autocontenidas (`Cliente`, `GestorClientes`), facilitando el mantenimiento y la localización de errores.
- **Reutilización de Código:** Mediante la herencia, las propiedades y métodos comunes a todos los clientes (identificador, nombre, email, teléfono, dirección) se centralizan en la superclase `Cliente`, evitando la duplicación de código en las subclases.
- **Extensibilidad:** Añadir nuevos tipos de clientes en el futuro (por ejemplo, `ClienteVip` o `ClienteGubernamental`) no requiere modificar el código existente, cumpliendo con principios de diseño sólido.
- **Mantenibilidad y Seguridad:** El uso de encapsulación protege el estado interno de los objetos, permitiendo aplicar validaciones estrictas antes de modificar los atributos.

---

## 2. Pilares de la POO Aplicados en el Sistema

### A. Encapsulación
Los atributos de la clase `Cliente` han sido declarados como privados (anteponiendo doble guion bajo, ej. `__identificador`, `__nombre`, `__email`). El acceso y modificación de estos atributos está estrictamente controlado a través de métodos de acceso públicos (`getIdentificador()`, `getNombre()`, etc.) y validaciones en los constructores. Esto previene la inyección de estados inválidos o inconsistentes en el sistema.

### B. Herencia
Se implementó una jerarquía de clases donde la clase base `Cliente` transfiere sus atributos y métodos fundamentales a tres especializaciones:
* `ClienteRegular` hereda de `Cliente` e incorpora el atributo `puntos_acumulados`.
* `ClientePremium` hereda de `Cliente` e incorpora `nivel_membresia` y `porcentaje_descuento`.
* `ClienteCorporativo` hereda de `Cliente` e incorpora `empresa` y `limite_credito`.
La reutilización se logra invocando explícitamente al constructor de la clase padre mediante la función `super().__init__(...)`.

### C. Polimorfismo
El método `obtener_datos()` está presente tanto en la superclase como en cada una de las subclases. Cada subclase sobrescribe (*override*) este método para extender la cadena de texto original con sus atributos específicos (`super().obtener_datos() + " | ..."`). Cuando el sistema recorre la lista de clientes polimórficamente, cada objeto responde con su formato correspondiente sin necesidad de evaluar condicionales de tipo en tiempo de ejecución.

---

## 3. Modelo UML y Relaciones entre Clases

A continuación se describe la estructura del diagrama de clases UML diseñado para el sistema GIC:

```text
+-------------------------------------------------------------------+
|                          GestorClientes                           |
+-------------------------------------------------------------------+
| - clientes: List[Cliente]                                         |
+-------------------------------------------------------------------+
| + crearCliente(tipo, id, nombre, email, tel, dir, d1, d2)         |
| + editar_cliente(id, tipo, nombre, email, tel, dir, d1, d2)       |
| + eliminar_cliente(id)                                            |
| + buscar_cliente(id): Cliente                                     |
| + guardar_clientes_txt()                                          |
| + guardar_clientes_csv()                                          |
| + guardar_actividad(mensaje)                                      |
+-------------------------------------------------------------------+
                                  |
                                  | Agregación (1..*)
                                  v
+-------------------------------------------------------------------+
|                              Cliente                              |
+-------------------------------------------------------------------+
| - __identificador                                                 |
| - __nombre                                                        |
| - __email                                                         |
| - __telefono                                                      |
| - __direccion                                                     |
+-------------------------------------------------------------------+
| + getIdentificador()                                              |
| + getNombre()                                                     |
| + getEmail()                                                      |
| + getTelefono()                                                   |
| + getDireccion()                                                  |
| + obtener_datos(): str                                            |
+-------------------------------------------------------------------+
         ^                         ^                         ^
         | (Herencia)              | (Herencia)              | (Herencia)
+------------------+      +------------------+      +------------------+
|  ClienteRegular  |      |  ClientePremium  |      |ClienteCorporativo|
+------------------+      +------------------+      +------------------+
| - __puntos_...   |      | - __nivel_...    |      | - __empresa      |
|                  |      | - __porcentaje.. |      | - __limite_...   |
+------------------+      +------------------+      +------------------+
| + obtener_datos()|      | + obtener_datos()|      | + obtener_datos()|
+------------------+      +------------------+      +------------------+
```

### Descripción de Relaciones:
1. **Asociación / Agregación:** La clase `GestorClientes` mantiene una relación de agregación con la clase `Cliente`, conteniendo una lista dinámica de objetos de tipo `Cliente` (`self.clientes = []`).
2. **Herencia (Generalización):** Las clases `ClienteRegular`, `ClientePremium` y `ClienteCorporativo` generalizan de la superclase `Cliente`.
