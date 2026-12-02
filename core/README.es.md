
<div align="center">

  <img src="../assets/branding/banner.jpg"
       alt="POIDE Deck"
       width="100%">

  <h1>POIDE Deck Core</h1>

  <p>
    Motor modular de automatización de escritorio para POIDE Deck.
  </p>

  <img src="https://img.shields.io/badge/Version-v0.1.0-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-3.11-E5BA99?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Platform-Windows_11-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tests-680_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/License-MIT-E5BA99?style=for-the-badge">

  <p>
    <a href="README.md">English</a> |
    <strong>Español</strong> |
    <a href="../README.es.md">Proyecto principal</a>
  </p>

</div>

---

## Descripción general

<img align="right" src="../assets/mascot/developer.png"
     width="180" alt="Mascota desarrolladora de software de POIDE">

**POIDE Deck Core** es el motor de automatización de
escritorio responsable de transformar los eventos físicos
de POIDE Deck en acciones de software configurables.

Establece comunicación con el ESP32, valida los eventos
recibidos, resuelve las asignaciones y ejecuta los
comportamientos correspondientes sobre el sistema
operativo anfitrión.

Core está implementado como una aplicación modular
en Python y funciona independientemente de la futura
interfaz gráfica POIDE Deck Studio.

Las asignaciones se almacenan localmente mediante JSON,
permitiendo personalizar el dispositivo sin modificar
el código fuente de Python ni volver a cargar el firmware.

<br clear="all">

| Propiedad | Valor |
| :--- | :--- |
| Versión de Core | 0.1.0 |
| Firmware de referencia | v0.4 — Cardboard Edition |
| Sistema operativo validado | Windows 11 |
| Versión de Python validada | 3.11.9 |
| Arquitectura | Monolito modular |
| Interfaz de usuario | Línea de comandos |
| Comunicación | Serial USB |
| Configuración | JSON, esquema versión 1 |
| Capacidad de acciones | 90 asignaciones |
| Tipos de acciones integradas | 5 |
| Pruebas automatizadas | 680 aprobadas |

---

## Características

- Detección automática de dispositivos seriales candidatos.
- Selección manual e interactiva del puerto serial.
- Comunicación serial no bloqueante.
- Interpretación y validación estructurada de eventos.
- Motor extensible de ejecución de acciones.
- Pulsaciones individuales y atajos de teclado.
- Lanzamiento de aplicaciones y apertura del navegador.
- Registro de mensajes de diagnóstico.
- Configuraciones JSON persistentes.
- Validación estructural y funcional de configuraciones.
- Reemplazo completo de asignaciones activas únicamente
  cuando todas superan la validación.
- Reemplazo atómico de archivos de configuración.
- Modos de demostración independientes.
- Resultados estructurados y gestión de errores.
- Pruebas unitarias y de integración automatizadas.

---

## Requisitos

### Requisitos del sistema

- Windows 11.
- Python 3.11, siendo la versión 3.11.9 la validada.
- Git para clonar el repositorio.
- Controladores USB serial correspondientes.
- Dispositivo POIDE Deck compatible con firmware v0.4.
- Cable USB de datos.

No se requiere hardware físico para ejecutar la suite
de pruebas automatizadas.

Linux y macOS no han sido validados.

### Dependencias

| Dependencia | Propósito |
| :--- | :--- |
| PySerial | Comunicación serial con el dispositivo |
| PyAutoGUI | Automatización de teclado |
| pytest | Pruebas automatizadas y desarrollo |

Las dependencias de producción están definidas en
`requirements.txt`.

Las dependencias de desarrollo están definidas en
`requirements-dev.txt`, que incluye las de producción.

Las versiones de las dependencias todavía no están fijadas.

---

## Instalación

### 1. Clonar el repositorio

```powershell
git clone https://github.com/Elluis9550/poide-deck.git
cd poide-deck/core
```

### 2. Crear un entorno virtual

```powershell
python -m venv .venv
```

### 3. Activar el entorno

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar las dependencias de producción

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 5. Verificar la instalación

```powershell
python main.py --help
```

Uso esperado:

```text
usage: main.py [-h] [--port PORT]
               [--config CONFIG | --demo |
                --demo-keyboard | --demo-launcher]
```

Todos los comandos posteriores de este documento
asumen que el directorio de trabajo es `core/`.

---

## Inicio rápido

<img align="right" src="../assets/mascot/deck-user.png"
     width="180" alt="Mascota de POIDE utilizando el Deck">

Conecta POIDE Deck al computador mediante un cable USB
de datos.

Cierra el monitor serial de Arduino y cualquier otra
aplicación que pueda estar utilizando el puerto serial.

Inicia la demostración de diagnóstico:

```powershell
python main.py --demo
```

Core busca automáticamente dispositivos USB serial
candidatos compatibles.

Presiona SW1 en la página 1.

Salida esperada:

```text
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

Presiona `Ctrl+C` en la terminal para detener Core.

Si la detección automática no está disponible,
especifica manualmente el puerto serial:

```powershell
python main.py --demo --port COM5
```

Reemplaza `COM5` por el puerto asignado a tu dispositivo.

<br clear="all">

---

## Comunicación serial

La Cardboard Edition de referencia utiliza un puente
USB a UART Silicon Labs CP210x.

| Parámetro | Valor |
| :--- | :--- |
| Transporte | Serial USB |
| Velocidad | 115200 baudios |
| Bits de datos | 8 |
| Paridad | Ninguna |
| Bits de parada | 1 |
| Timeout de lectura | 0 |
| Codificación | UTF-8 |
| Delimitador de mensajes | LF |
| VID del candidato | `0x10C4` |
| PID del candidato | `0xEA60` |
| Pausa de escucha sin datos | 10 ms |

Core selecciona automáticamente el puerto cuando
detecta exactamente un candidato compatible.

Cuando detecta múltiples candidatos, proporciona
una selección interactiva del puerto.

La coincidencia de VID y PID identifica dispositivos
USB serial candidatos. No autentica el firmware conectado.

Ejemplo de evento de acción:

```text
[ACTION] ID: 90 | PAGE: 15 | SW: 6
```

Para conocer el formato completo de los mensajes,
consulta la [documentación del protocolo serial](../docs/serial-protocol.md).

---

## Interfaz de línea de comandos

| Argumento | Descripción |
| :--- | :--- |
| `--port PORT` | Especificar manualmente el puerto serial |
| `--config PATH` | Cargar una configuración JSON personalizada |
| `--demo` | Activar acciones de diagnóstico |
| `--demo-keyboard` | Activar la demostración de teclado |
| `--demo-launcher` | Activar la demostración de aplicaciones y navegador |
| `--help` | Mostrar los argumentos disponibles |

### Ejecución predeterminada

```powershell
python main.py
```

Core carga `config/config.json` cuando el archivo existe.

Si el archivo predeterminado no existe, Core inicia
sin asignaciones de acciones.

Si el archivo existe pero es inválido, el inicio
se rechaza antes de establecer comunicación serial.

### Configuración personalizada

```powershell
python main.py --config config/config.example.json
```

La configuración personalizada debe existir y superar
la validación estructural y funcional.

### Configuración personalizada con selección manual del puerto

```powershell
python main.py --config config/config.example.json --port COM5
```

El argumento `--config` y todos los modos de
demostración son mutuamente excluyentes.

El argumento `--port` puede combinarse con
cualquier modo de ejecución.

### Códigos de salida

| Código | Significado |
| ---: | :--- |
| 0 | Finalización normal de la aplicación |
| 1 | Error de configuración, comunicación serial o error inesperado |
| 2 | Argumentos de línea de comandos inválidos |

El fallo de una acción individual no implica
necesariamente la finalización de Core.

La aplicación también puede finalizar normalmente
cuando no existe un dispositivo serial disponible.

---

## Modos de demostración

Los modos de demostración utilizan asignaciones
temporales en memoria e ignoran la configuración
personal predeterminada.

No modifican los archivos de configuración persistentes.

### Demostración de diagnóstico

```powershell
python main.py --demo
```

| ID | Página | Interruptor | Comportamiento |
| ---: | ---: | :---: | :--- |
| 1 | 1 | SW1 | Hello from POIDE Deck! |
| 2 | 1 | SW2 | Second action executed! |
| 90 | 15 | SW6 | POIDE Deck is alive! |

### Demostración de teclado

```powershell
python main.py --demo-keyboard
```

| ID | Interruptor | Comportamiento |
| ---: | :---: | :--- |
| 1 | SW1 | Ctrl+A |
| 2 | SW2 | Ctrl+C |
| 3 | SW3 | Ctrl+V |
| 4 | SW4 | Enter |
| 5 | SW5 | Disminuir volumen |
| 6 | SW6 | Aumentar volumen |

Utiliza una aplicación de pruebas como el Bloc de
notas para verificar los atajos de teclado de forma segura.

### Demostración de aplicaciones y navegador

```powershell
python main.py --demo-launcher
```

| ID | Interruptor | Comportamiento |
| ---: | :---: | :--- |
| 1 | SW1 | Abrir Bloc de notas |
| 2 | SW2 | Abrir Calculadora |
| 3 | SW3 | Abrir Explorador de archivos |
| 4 | SW4 | Abrir GitHub |
| 5 | SW5 | Abrir el repositorio de POIDE Deck |
| 6 | SW6 | Abrir la página de Instagram de POIDE |

Los ejecutables requeridos deben estar disponibles
en el sistema.

Todos los identificadores no incluidos permanecen
sin asignación.

---

## Acciones integradas

Core registra cinco implementaciones de acciones
durante su inicialización.

Registrar un tipo de acción no implica asignarlo
automáticamente a un botón físico.

| Tipo de acción | Parámetros |
| :--- | :--- |
| `debug.log` | `message` |
| `keyboard.press` | `key` |
| `keyboard.hotkey` | `keys` |
| `application.launch` | `path`, `args` opcional |
| `browser.open` | `url` |

### Registro de diagnóstico

```json
{
    "message": "POIDE Deck is alive!"
}
```

Tipo de acción: `debug.log`.

Escribe un mensaje no vacío en el registro
de la aplicación.

### Pulsación individual de teclado

```json
{
    "key": "enter"
}
```

Tipo de acción: `keyboard.press`.

Ejecuta una tecla admitida por PyAutoGUI.

Los nombres de las teclas se normalizan antes
de la ejecución.

### Atajo de teclado

```json
{
    "keys": ["ctrl", "shift", "esc"]
}
```

Tipo de acción: `keyboard.hotkey`.

Requiere al menos dos teclas válidas.

Los nombres duplicados después de la normalización
son rechazados.

### Lanzamiento de aplicaciones

```json
{
    "path": "notepad.exe",
    "args": []
}
```

Tipo de acción: `application.launch`.

Admite ejecutables `.exe` de Windows identificados
mediante una ruta absoluta válida o un nombre
de ejecutable que pueda localizarse.

Los argumentos son opcionales y se representan
mediante un arreglo JSON de cadenas.

Las aplicaciones se inician utilizando
`subprocess.Popen()` con `shell=False`.

Esto no constituye un sandbox de ejecución.

### Apertura del navegador

```json
{
    "url": "https://github.com/Elluis9550/poide-deck"
}
```

Tipo de acción: `browser.open`.

Solicita la apertura de una URL HTTP o HTTPS
mediante el navegador del sistema.

Los esquemas de URL no admitidos y las credenciales
incluidas en la dirección son rechazados.

La apertura del navegador no verifica que el
sitio web solicitado cargue correctamente.

---

## Configuración persistente

<img align="right" src="../assets/mascot/engineer.png"
     width="160" alt="Mascota de ingeniería de POIDE">

POIDE Deck Core almacena las asignaciones de acciones
configurables mediante archivos JSON locales.

La versión actual del esquema de configuración es `1`.

### Archivos de configuración

| Archivo | Propósito |
| :--- | :--- |
| `config/config.example.json` | Configuración pública de ejemplo |
| `config/config.json` | Configuración personal predeterminada |

La configuración personal predeterminada se encuentra
excluida de Git mediante el archivo `.gitignore`
de la raíz.

Otras configuraciones personalizadas no se
excluyen automáticamente.

<br clear="all">

### Crear una configuración personal

```powershell
if (-not (Test-Path .\config\config.json)) {
    Copy-Item .\config\config.example.json .\config\config.json
}
```

Este comando conserva cualquier perfil personal existente.

Edita `config/config.json` mediante un editor de texto
y reinicia Core para aplicar los cambios.

### Perfil de ejemplo

```json
{
    "schema_version": 1,
    "name": "My POIDE Workspace",
    "bindings": [
        {
            "action_id": 1,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "c"]
            }
        },
        {
            "action_id": 2,
            "action_type": "keyboard.hotkey",
            "parameters": {
                "keys": ["ctrl", "v"]
            }
        },
        {
            "action_id": 90,
            "action_type": "debug.log",
            "parameters": {
                "message": "POIDE Deck is alive!"
            }
        }
    ]
}
```

### Correspondencia de identificadores

```text
ID de acción = (Página - 1) * 6 + Interruptor
```

| Página | Interruptor | ID de acción |
| ---: | ---: | ---: |
| 1 | 1 | 1 |
| 1 | 6 | 6 |
| 2 | 1 | 7 |
| 15 | 1 | 85 |
| 15 | 6 | 90 |

SW7 y SW8 están reservados para la navegación
entre páginas.

### Reglas de validación

- El objeto principal debe contener exactamente
  `schema_version`, `name` y `bindings`.
- Únicamente se admite la versión 1 del esquema.
- Los nombres de configuraciones no pueden estar vacíos.
- Cada asignación debe contener exactamente
  `action_id`, `action_type` y `parameters`.
- Los identificadores deben ser enteros entre 1 y 90.
- No se admiten valores booleanos como identificadores.
- Se rechazan identificadores y claves JSON duplicadas.
- Los parámetros deben ser objetos JSON válidos.
- Se rechazan valores numéricos no finitos.
- Los tipos de acciones deben estar registrados
  antes de aplicar la configuración.
- Los parámetros deben superar la validación funcional
  específica de cada acción.
- Se admiten configuraciones vacías y parciales.

Las configuraciones inválidas no reemplazan parcialmente
las asignaciones activas.

### Perfil público de ejemplo

Ejecuta directamente la plantilla incluida:

```powershell
python main.py --config config/config.example.json
```

| ID | Página | Interruptor | Acción |
| ---: | ---: | :---: | :--- |
| 1 | 1 | SW1 | Abrir Bloc de notas |
| 2 | 1 | SW2 | Copiar |
| 3 | 1 | SW3 | Pegar |
| 4 | 1 | SW4 | Abrir el repositorio de POIDE Deck |
| 5 | 1 | SW5 | Disminuir volumen |
| 6 | 1 | SW6 | Aumentar volumen |
| 90 | 15 | SW6 | Registro de diagnóstico |

---

## Arquitectura interna

Core sigue una arquitectura de monolito modular.

Las capas de transporte serial, interpretación de
eventos, gestión de configuraciones y ejecución de
acciones tienen responsabilidades independientes.

```mermaid
flowchart TD
    HW[Firmware ESP32] --> USB[Serial USB]
    USB --> SM[SerialManager]
    SM --> EP[EventParser]
    EP --> PC[PoideCore]
    PC --> AE[ActionEngine]

    JSON[Configuración JSON] --> CM[ConfigManager]
    CM --> PC

    AE --> Registry[Tipos de acciones registrados]
    AE --> Bindings[Asignaciones de acciones]
    AE --> Action[Acción concreta]
    Action --> Result[ActionResult]
    Result --> Log[Registro de la aplicación]
```

### Componentes

| Componente | Responsabilidad |
| :--- | :--- |
| `main.py` | Argumentos CLI, inicio y gestión de excepciones |
| `PoideCore` | Ciclo de vida y coordinación de eventos |
| `SerialManager` | Detección de dispositivos y transporte serial |
| `EventParser` | Interpretación y validación del protocolo |
| `DeckEvent` | Representación estructurada de eventos |
| `ActionEngine` | Registro, asignación y ejecución de acciones |
| `BaseAction` | Contrato común de implementación de acciones |
| `ActionBinding` | Asociación entre un identificador y una acción |
| `ActionResult` | Resultado estructurado de ejecución |
| `ConfigManager` | Validación y persistencia de configuraciones |
| `DeckConfig` | Modelo de datos de configuración |

### Resultados de ejecución

| Estado | Significado |
| :--- | :--- |
| `SUCCESS` | La acción finalizó sin generar excepciones |
| `UNASSIGNED` | El identificador no tiene una acción asignada |
| `UNKNOWN_ACTION` | La implementación requerida no está registrada |
| `INVALID_PARAMETERS` | Los parámetros no superaron la validación |
| `EXECUTION_ERROR` | Ocurrió un error inesperado de validación o ejecución |
| `INVALID_EVENT` | El evento no constituye una acción válida |

Un resultado satisfactorio no constituye una
confirmación independiente de todos los efectos
externos sobre el sistema operativo.

---

## Uso programático

Los componentes de Core también pueden utilizarse
directamente desde Python.

Estas interfaces permiten una futura integración
con aplicaciones de nivel superior como
POIDE Deck Studio.

### Cargar una configuración sin conectar hardware

```python
from poide_core.config_manager import ConfigManager

config = ConfigManager.load(
    "config/config.example.json"
)

print(config.name)
print(config.binding_count)
```

Salida esperada:

```text
POIDE Deck Example
7
```

### Cargar y aplicar una configuración

```python
from poide_core.core import PoideCore

core = PoideCore()

config = core.load_configuration(
    "config/config.example.json"
)

print(core.action_engine.list_bindings())
```

Cargar una configuración no abre el puerto serial
ni ejecuta las acciones asignadas.

### Crear y guardar una configuración

```python
from poide_core.action_models import ActionBinding
from poide_core.config_models import DeckConfig
from poide_core.config_manager import ConfigManager

config = DeckConfig(
    name="Custom Workspace",
    bindings=(
        ActionBinding(
            action_id=1,
            action_type="debug.log",
            parameters={"message": "Hello POIDE!"},
        ),
    ),
)

ConfigManager.save(config, "config/custom.json")
```

La operación de guardado valida la estructura, escribe
un archivo temporal y reemplaza atómicamente el destino.

Si el archivo de destino ya existe, se reemplaza.

Guardar una configuración no la activa, y la
validación estructural no garantiza que todas las
acciones sean funcionalmente válidas.

### Aplicar una configuración a un motor existente

```python
ConfigManager.apply(config, core.action_engine)
```

El conjunto completo de asignaciones se reemplaza
únicamente después de superar la validación funcional.

Una configuración vacía elimina las asignaciones activas
sin eliminar los tipos de acciones registrados.

### Extender el motor de acciones

Las nuevas implementaciones deben heredar de
`BaseAction` e implementar:

- `action_type`
- `validate(parameters)`
- `execute(parameters)`

Deben registrarse explícitamente mediante `ActionEngine`.

La carga dinámica de plugins de terceros no se
encuentra implementada actualmente.

---

## Estructura del proyecto

```text
core/
├── config/
│   └── config.example.json
├── poide_core/
│   ├── actions/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── debug.py
│   │   ├── keyboard.py
│   │   └── launcher.py
│   ├── __init__.py
│   ├── action_engine.py
│   ├── action_models.py
│   ├── config_manager.py
│   ├── config_models.py
│   ├── core.py
│   ├── event_parser.py
│   ├── events.py
│   └── serial_manager.py
├── tests/
├── main.py
├── README.md
├── README.es.md
├── requirements.txt
└── requirements-dev.txt
```

Los entornos locales, las cachés y la configuración
personal predeterminada se omiten de la estructura
pública del código fuente.

---

## Pruebas

<img align="right" src="../assets/mascot/debugger.png"
     width="160" alt="Mascota de POIDE realizando pruebas y depuración">

Core está respaldado por pruebas unitarias, pruebas
de integración y comprobaciones de aceptación física.

Instala las dependencias de desarrollo:

```powershell
python -m pip install -r requirements-dev.txt
```

Ejecuta la suite completa:

```powershell
python -m pytest -q
```

Resultado final registrado:

```text
680 passed in 1.49s
```

<br clear="all">

### Distribución de pruebas

| Área de pruebas | Casos |
| :--- | ---: |
| Ciclo de vida de Core | 4 |
| Comunicación serial | 15 |
| Interpretación e integración de eventos | 150 |
| Motor de acciones e integración | 94 |
| Acciones de teclado e integración | 107 |
| Lanzadores de aplicaciones y navegador | 143 |
| Configuración persistente | 167 |
| **Total** | **680** |

Las pruebas de configuración persistente incluyen:

| Archivo de pruebas | Casos |
| :--- | ---: |
| `test_config_validation.py` | 64 |
| `test_config_manager.py` | 62 |
| `test_config_integration.py` | 41 |

### Ejecutar una suite individual

```powershell
python -m pytest tests/test_config_manager.py -v
```

Las pruebas automatizadas simulan la comunicación
serial y las interacciones externas con el sistema
operativo cuando corresponde.

### Aceptación física

El último hito de configuración superó 25 de 25
comprobaciones de aceptación utilizando el prototipo
físico Cardboard Edition, según lo reportado por
el mantenedor del proyecto.

Entorno de validación:

- Windows 11.
- Python 3.11.9.
- Firmware v0.4.
- Comunicación serial USB a 115200 baudios.

Fecha de validación: 30 de noviembre de 2026.

Los resultados no representan una certificación
independiente, una medición formal de cobertura
de código ni una evaluación de rendimiento.

---

## Solución de problemas

| Problema | Acción recomendada |
| :--- | :--- |
| Faltan dependencias | Activa el entorno virtual e instala las dependencias |
| PowerShell bloquea la activación | Utiliza directamente el ejecutable Python del entorno virtual |
| No se detecta un dispositivo | Comprueba la conexión USB y utiliza `--port` |
| Acceso serial denegado | Cierra las aplicaciones que utilizan el puerto serial |
| Configuración inválida | Verifica la sintaxis JSON, el esquema y los parámetros |
| Acción sin asignación | Agrega una asignación para el identificador correspondiente |
| Fallo al iniciar una aplicación | Comprueba el nombre o la ruta absoluta del ejecutable |
| Fallo de un atajo de teclado | Comprueba la aplicación con el foco activo |
| Protección failsafe activada | Aleja el cursor de la esquina de la pantalla |
| Desconexión física | Reconecta el dispositivo y reinicia Core |

Si PowerShell bloquea la activación del entorno virtual,
puedes iniciar Core sin modificar la política de ejecución:

```powershell
.\.venv\Scripts\python.exe main.py --demo
```

También puedes instalar las dependencias mediante
ese intérprete:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

---

## Consideraciones de seguridad

Utiliza únicamente configuraciones confiables
que hayas revisado previamente.

Las acciones configuradas pueden iniciar aplicaciones,
abrir sitios web y enviar entradas de teclado
al sistema operativo.

Core no implementa:

- Autenticación del dispositivo.
- Firma o cifrado de configuraciones.
- Sandbox de ejecución de acciones.
- Aislamiento de privilegios del sistema operativo.

Los lanzadores de aplicaciones utilizan `shell=False`,
pero pueden iniciar explícitamente intérpretes de
comandos ejecutables cuando se configuran para ello.

Utiliza rutas absolutas confiables cuando corresponda.

El mecanismo de protección failsafe de PyAutoGUI
permanece habilitado.

Cargar o aplicar una configuración no ejecuta
automáticamente sus acciones.

Evita publicar configuraciones personales, argumentos
sensibles y rutas locales privadas.

---

## Limitaciones conocidas

- Windows 11 es la única plataforma validada.
- Las versiones de las dependencias no están fijadas.
- No existe interfaz gráfica de configuración.
- No existe instalador independiente ni aplicación empaquetada.
- No existe reconexión automática del dispositivo.
- No existe recarga automática de configuraciones.
- No existe un mecanismo de migración del esquema.
- No existe ejecución concurrente de acciones.
- No existe control de concurrencia para las escrituras.
- No existe un límite explícito de tamaño o profundidad
  para los documentos JSON.
- No se ha medido formalmente la cobertura de código.
- No se han realizado pruebas formales de estrés o rendimiento.

El reemplazo atómico reduce el riesgo de configuraciones
parcialmente escritas, pero no garantiza durabilidad
absoluta ante cortes eléctricos o modificaciones concurrentes.

Estas limitaciones serán consideradas conforme continúe
el desarrollo.

---

## Estado del desarrollo

La fase 03 — POIDE Deck Core está funcionalmente completada.

- [x] Núcleo de escritorio en Python
- [x] Comunicación serial con el dispositivo
- [x] Interpretación y validación de eventos
- [x] Motor de ejecución de acciones
- [x] Atajos de teclado integrados
- [x] Lanzadores de aplicaciones y navegador
- [x] Configuración JSON persistente

La siguiente fase de desarrollo prevista es
POIDE Deck Studio.

Studio incorporará capacidades gráficas de configuración,
preservando la separación entre la interfaz de escritorio
y el motor de automatización subyacente.

---

## Documentación relacionada

| Documento | Descripción |
| :--- | :--- |
| [POIDE Deck](../README.es.md) | Documentación principal del proyecto |
| [Primeros pasos](../docs/getting-started.md) | Instalación y configuración inicial |
| [Hardware](../docs/hardware.md) | Construcción y conexiones del hardware |
| [Firmware](../docs/firmware.md) | Documentación del firmware ESP32 |
| [Protocolo serial](../docs/serial-protocol.md) | Protocolo de comunicación |
| [Registro de cambios](../CHANGELOG.md) | Historial de desarrollo |

---


### Documentación técnica especializada

| Documento | Descripción |
| :--- | :--- |
| [Arquitectura de Core](../docs/core-architecture.md) | Arquitectura interna, responsabilidades de los componentes y decisiones de diseño. |
| [Configuración persistente](../docs/configuration.md) | Esquema JSON, validación y API de persistencia. |
| [Catálogo de acciones](../docs/actions.md) | Acciones integradas, contratos de parámetros y extensibilidad. |
| [Referencia CLI](../docs/cli.md) | Argumentos, modos de ejecución y comportamiento en tiempo de ejecución. |
| [Pruebas y aseguramiento de calidad](../docs/testing.md) | Pruebas automatizadas, historial de regresión y aceptación física. |
| [Solución de problemas](../docs/troubleshooting.md) | Procedimientos de diagnóstico, incidencias conocidas y estrategias de recuperación. |

**Nota:** La documentación técnica especializada está disponible actualmente en inglés.

---


## Desarrollo asistido por inteligencia artificial

Se utilizaron herramientas de inteligencia artificial
como apoyo para propuestas arquitectónicas, generación
de código, pruebas, explicaciones técnicas y documentación.

El mantenedor definió el alcance, aprobó las decisiones
técnicas, integró la implementación y realizó las
validaciones locales de software y hardware.

La asistencia mediante IA no constituye una certificación
independiente de calidad, seguridad o autoría.

Consulta la [declaración de uso de IA](../AI-USAGE.md)
para obtener información adicional.

---

## Licencia

El código fuente de POIDE Deck Core se distribuye bajo
la [Licencia MIT](../LICENSE), sujeto a las condiciones
de licenciamiento del proyecto y los derechos disponibles
de los colaboradores.

La documentación técnica se proporciona bajo CC BY 4.0
en la medida en que puedan concederse los derechos
correspondientes.

Las dependencias de terceros permanecen sujetas
a sus respectivas licencias.

Consulta:

- [Licenciamiento del proyecto](../LICENSING.md)
- [Política de marca](../BRANDING.md)
- [Declaración de uso de IA](../AI-USAGE.md)

---

<div align="center">

  <img src="../assets/branding/logo-poide.png"
       width="150"
       alt="POIDE">

  <p><strong>Construir tecnología. Compartir conocimiento.</strong></p>

  <sub>Diseñado y desarrollado en Colombia.</sub>

</div>
