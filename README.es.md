
<div align="center">
  <img src="assets/branding/banner.jpg"
       alt="POIDE Deck"
       width="100%">

  <br>

  <img src="https://img.shields.io/badge/Firmware-v0.4-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Core-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Studio-v0.1.0-C38B68?style=for-the-badge">
  <img src="https://img.shields.io/badge/Hardware-ESP32-C38B68?style=for-the-badge&logo=espressif&logoColor=white">
  <img src="https://img.shields.io/badge/Python-3.11-E5BA99?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Platform-Windows_11-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Tests-1474_Passed-2E7D32?style=for-the-badge">
  <img src="https://img.shields.io/badge/License-MIT-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Status-In_Development-C27850?style=for-the-badge">

  <p>
    <a href="README.md">English</a> |
    <strong>Español</strong>
  </p>
</div>

---

## ¿Qué es POIDE Deck?

<img align="right" src="assets/mascot/welcome.png" width="180" alt="Mascota de POIDE dando la bienvenida">

**POIDE Deck** es un controlador de macros programable de código
abierto, basado en ESP32, construido con hardware reciclado
y respaldado por un motor modular de automatización de escritorio.

El proyecto explora cómo los componentes electrónicos asequibles
y el software de código abierto pueden transformar las
interacciones físicas cotidianas en automatizaciones digitales
personalizables.

Nacido como un prototipo experimental de cartón, POIDE Deck
busca ofrecer una alternativa accesible y extensible a los
controladores de macros comerciales.

El proyecto contempla tres componentes complementarios:

- **POIDE Deck Hardware:** controlador físico de entradas.
- **POIDE Deck Core:** motor de automatización de escritorio
  y ejecución de acciones.
- **POIDE Deck Studio:** aplicación gráfica para configurar perfiles,
  gestionar el dispositivo y ejecutar acciones.

Los tres componentes son funcionales.

POIDE Deck Studio v0.1.0 ha completado su implementación gráfica,
integración con el dispositivo, operación autónoma de escritorio
y validación técnica de distribución para Windows.

La aplicación dispone de una distribución autónoma y un instalador
que permiten utilizar Studio sin instalar Python ni configurar
manualmente sus dependencias.

<br clear="all">

---

## Características principales

<table>
  <tr>
    <td align="center" width="25%">
      <h1>8</h1>
      Interruptores mecánicos
    </td>
    <td align="center" width="25%">
      <h1>15</h1>
      Páginas de navegación
    </td>
    <td align="center" width="25%">
      <h1>90</h1>
      Espacios de acción
    </td>
    <td align="center" width="25%">
      <h1>4</h1>
      Indicadores LED binarios
    </td>
  </tr>
</table>

### Hardware y firmware

- Controlador de hardware basado en ESP32.
- Ocho interruptores mecánicos reciclados.
- Seis botones de acción y dos de navegación.
- Quince páginas seleccionables.
- Indicación binaria de página de cuatro bits.
- Control antirrebote independiente por software.
- Navegación circular entre páginas.
- Comunicación serial mediante USB.
- Noventa identificadores de acción únicos.

### Automatización de escritorio

- Núcleo modular de escritorio desarrollado en Python.
- Detección automática de dispositivos seriales candidatos compatibles.
- Selección manual e interactiva del puerto serial.
- Comunicación serial no bloqueante.
- Interpretación y validación estructurada de eventos.
- Motor extensible de ejecución de acciones.
- Pulsaciones individuales de teclado.
- Combinaciones de múltiples teclas.
- Lanzamiento configurable de aplicaciones.
- Apertura de sitios web mediante HTTP y HTTPS.
- Acciones de registro de diagnóstico.
- Configuración JSON persistente.
- Interfaz de línea de comandos.
- Modos de demostración independientes.
- Cierre controlado de la aplicación.

### Configuración y confiabilidad

- Hasta 90 asignaciones de acciones configurables.
- Compatibilidad con configuraciones parciales y vacías.
- Formato de configuración JSON versionado.
- Validación estructural y funcional de configuraciones.
- Rechazo de identificadores y claves JSON duplicadas.
- Reemplazo completo de asignaciones activas únicamente
  cuando todas superan la validación.
- Reemplazo atómico de archivos durante el guardado.
- Copias defensivas de los parámetros de acciones.
- Resultados estructurados de ejecución.
- Gestión de errores y registros de diagnóstico.
- Pruebas unitarias y de integración automatizadas.
- Pruebas de aceptación con hardware real.

### POIDE Deck Studio

- Interfaz gráfica PySide6 / Qt Quick.
- Edición visual de los 90 espacios de acción.
- Selección de ejecutables e iconos nativos de aplicaciones.
- Perfiles JSON: New, Open, Save, Save As y Duplicate.
- Protección de cambios no guardados y sobrescrituras.
- Detección serial y gestión de la conexión del dispositivo.
- Estado del firmware, página física e indicadores LED binarios.
- Registro de eventos con hora y resultados de ejecución.
- Ejecución automática cuando el dispositivo está conectado y Ready.
- Página de edición independiente de la navegación física.

### Operación autónoma de escritorio

- Integración nativa con la bandeja del sistema.
- Ejecución de acciones con la ventana principal oculta.
- Restauración de la ventana desde la bandeja.
- Prevención de instancias duplicadas.
- Activación de la instancia existente.
- Protección de perfiles con cambios no guardados.
- Liberación controlada de recursos durante la salida definitiva.

### Preferencias persistentes de la aplicación

- Configuración gráfica de las preferencias de Studio.
- Inicio automático con Windows.
- Inicio opcional en segundo plano.
- Recuperación del último perfil utilizado.
- Selección de un perfil predeterminado.
- Inicio con un perfil vacío.
- Conexión automática del dispositivo.
- Reconexión automática con intervalos progresivos.
- Identificación persistente del dispositivo USB.
- Respeto de las desconexiones intencionales.
- Restauración de preferencias predeterminadas.

### Distribución para Windows

- Aplicación autónoma empaquetada mediante PyInstaller.
- Instalador para Windows x64 desarrollado con Inno Setup.
- Instalación por usuario sin privilegios administrativos.
- Asistente de instalación en inglés y español.
- Accesos directos en el menú Inicio y escritorio.
- Integración con las aplicaciones instaladas de Windows.
- Migración del registro de inicio automático.
- Conservación de preferencias y perfiles personales.
- Desinstalación controlada.
- Distribución optimizada de dependencias.
- Inclusión de licencias y avisos de terceros.
- Validación de instalación sin conexión en Windows Sandbox.

### Desarrollo futuro

- Acciones integradas adicionales.
- Ampliación de las capacidades de automatización.
- Validación en plataformas adicionales.
- Mejoras derivadas de la retroalimentación de la comunidad.

---

## Hardware y Cardboard Edition

<img align="right" src="assets/mascot/engineer.png" width="200" alt="Mascota de ingeniería de hardware de POIDE">

POIDE Deck comenzó como un experimento de reciclaje de hardware,
electrónica y automatización programable.

El primer prototipo funcional, conocido como **Cardboard Edition**,
fue ensamblado utilizando interruptores recuperados de un teclado
mecánico, una placa de desarrollo ESP32 y una carcasa de cartón
elaborada a mano.

El hardware original mantiene su compatibilidad con POIDE Deck Core
sin requerir modificaciones en el firmware ni en su diseño físico.

### Componentes de hardware

| Componente | Cantidad |
| :--- | :---: |
| Placa de desarrollo ESP32 | 1 |
| Interruptores mecánicos reciclados | 8 |
| LED rojos | 4 |
| Resistencias de 220 Ω | 4 |
| Cable USB | 1 |
| Carcasa de cartón | 1 |

<br clear="all">

<div align="center">
  <img src="docs/images/cardboard-edition.jpg"
       width="65%"
       alt="Prototipo POIDE Deck Cardboard Edition">

  <p><em>POIDE Deck v0.4 — Cardboard Edition</em></p>
</div>

Para consultar los diagramas de conexión y las asignaciones GPIO,
véase la [documentación de hardware](docs/hardware.md).

---

## Sistema de navegación binaria

POIDE Deck utiliza cuatro LED para representar la página activa
como un número binario de cuatro bits, eliminando la necesidad
de una pantalla dedicada.

Dos interruptores mecánicos permiten navegar entre las
15 páginas disponibles.

| Página | LED 8 | LED 4 | LED 2 | LED 1 | Binario |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1  | ⚫ | ⚫ | ⚫ | 🔴 | `0001` |
| 2  | ⚫ | ⚫ | 🔴 | ⚫ | `0010` |
| 3  | ⚫ | ⚫ | 🔴 | 🔴 | `0011` |
| 4  | ⚫ | 🔴 | ⚫ | ⚫ | `0100` |
| 5  | ⚫ | 🔴 | ⚫ | 🔴 | `0101` |
| 6  | ⚫ | 🔴 | 🔴 | ⚫ | `0110` |
| 7  | ⚫ | 🔴 | 🔴 | 🔴 | `0111` |
| 8  | 🔴 | ⚫ | ⚫ | ⚫ | `1000` |
| 9  | 🔴 | ⚫ | ⚫ | 🔴 | `1001` |
| 10 | 🔴 | ⚫ | 🔴 | ⚫ | `1010` |
| 11 | 🔴 | ⚫ | 🔴 | 🔴 | `1011` |
| 12 | 🔴 | 🔴 | ⚫ | ⚫ | `1100` |
| 13 | 🔴 | 🔴 | ⚫ | 🔴 | `1101` |
| 14 | 🔴 | 🔴 | 🔴 | ⚫ | `1110` |
| 15 | 🔴 | 🔴 | 🔴 | 🔴 | `1111` |

El estado binario `0000` está reservado intencionalmente
y no se utiliza como página de navegación.

### Identificación de acciones

Cada página contiene seis espacios de acción.

El firmware calcula un identificador de acción único mediante:

```text
ID de acción = (Página - 1) × 6 + Botón
```

Esto proporciona un total de:

**15 páginas × 6 botones = 90 espacios de acción únicos.**

| Página | Identificadores de acción disponibles |
| :---: | :---: |
| 1 | 01–06 |
| 2 | 07–12 |
| 3 | 13–18 |
| ... | ... |
| 14 | 79–84 |
| 15 | 85–90 |

La navegación es circular: avanzar desde la página 15 retorna
a la página 1, mientras que retroceder desde la página 1
retorna a la página 15.

Cada identificador puede asociarse con un comportamiento de
software diferente mediante la configuración de escritorio.

Modificar una asignación de acción no requiere volver
a cargar el firmware del ESP32.

---

## Arquitectura de software

<img align="right" src="assets/mascot/developer.png" width="200" alt="Mascota desarrolladora de software de POIDE">

POIDE Deck sigue una arquitectura modular que separa la
detección de entradas físicas de la ejecución de acciones
mediante software.

El ESP32 se encarga de detectar las pulsaciones, gestionar
las páginas de navegación y transmitir identificadores
de acción mediante una conexión serial USB.

POIDE Deck Core recibe estos mensajes, los interpreta como
eventos estructurados, valida su contenido y ejecuta las
acciones asignadas por el usuario.

El dispositivo no necesita conocer las aplicaciones,
los atajos de teclado ni los sitios web configurados.

Todas las asignaciones de acciones de software son
administradas por el equipo anfitrión.

<br clear="all">

### Vista general de la arquitectura

```mermaid
flowchart TD
    A[Hardware POIDE Deck] --> B[Serial USB]

    subgraph Core["POIDE Deck Core v0.1.0"]
        B --> C[SerialManager]
        C --> D[EventParser]
        D --> E[PoideCore]
        E --> F[ActionEngine]

        G[Configuración JSON] --> H[ConfigManager]
        H --> E

        F --> I[Registro de diagnóstico]
        F --> J[Pulsación de teclado]
        F --> K[Atajo de teclado]
        F --> L[Lanzador de aplicaciones]
        F --> M[Lanzador del navegador]
    end

    J --> N[Sistema operativo anfitrión]
    K --> N
    L --> N
    M --> N

```

Studio reutiliza componentes de Core mediante su controlador,
un servicio de comunicación serial y un trabajador de ejecución
en segundo plano.

La aplicación gráfica y la CLI independiente no deben acceder
simultáneamente al mismo puerto serial.

### Principios arquitectónicos

- Separación de responsabilidades entre hardware y software.
- Arquitectura de escritorio de monolito modular.
- Versionado independiente del firmware y el software.
- Representación estructurada de eventos.
- Registro explícito de tipos de acciones ejecutables.
- Separación entre validación de configuraciones y ejecución.
- Persistencia independiente de configuraciones.
- Extensibilidad mediante un contrato común de acciones.
- Componentes comprobables mediante la simulación
  de dependencias externas.

### Tecnologías utilizadas

| Capa | Tecnología | Estado |
| :--- | :--- | :--- |
| Hardware | ESP32 | Implementado |
| Firmware | C++ / Arduino | Implementado |
| Comunicación | Serial USB | Implementado |
| Núcleo de escritorio | Python | Implementado |
| Comunicación serial | PySerial | Implementado |
| Interpretación de eventos | Python / Expresiones regulares | Implementado |
| Automatización de teclado | PyAutoGUI | Implementado |
| Lanzamiento de aplicaciones | Python subprocess | Implementado |
| Apertura del navegador | Python webbrowser | Implementado |
| Configuración | JSON | Implementado |
| Pruebas automatizadas | pytest / unittest.mock | Implementado |
| Interfaz de escritorio | PySide6 / Qt Quick (QML) | Implementado |
| Preferencias de aplicación | JSON / Qt | Implementado |
| Operación en segundo plano | Qt System Tray | Implementado |
| Instancia única | Qt Local IPC | Implementado |
| Inicio con Windows | Registro de Windows | Implementado |
| Distribución autónoma | PyInstaller 6.22.3 | Implementado |
| Instalador de Windows | Inno Setup 6.7.3 | Validado |

### Compatibilidad con plataformas

| Plataforma | Estado |
| :--- | :--- |
| Windows 11 | Desarrollado y validado |
| Linux | No validado; futuro trabajo complementario |
| macOS | No validado |

POIDE Deck Core fue desarrollado y probado utilizando
Python 3.11.9 sobre Windows 11.

La compatibilidad con otras versiones de Python y otros
sistemas operativos no ha sido establecida formalmente.

---

## Acciones integradas

POIDE Deck Core dispone actualmente de cinco tipos
de acciones registradas.

| Tipo de acción | Descripción |
| :--- | :--- |
| `debug.log` | Escribir un mensaje de diagnóstico en el registro de la aplicación |
| `keyboard.press` | Ejecutar una pulsación individual de teclado |
| `keyboard.hotkey` | Ejecutar una combinación de teclas |
| `application.launch` | Iniciar un ejecutable de Windows configurado |
| `browser.open` | Abrir una URL HTTP o HTTPS mediante el navegador del sistema |

Estos tipos de acciones pueden reutilizarse en los
90 espacios disponibles utilizando diferentes parámetros.

### Ejemplos de uso

| Caso de uso | Tipo de acción | Ejemplo de parámetros |
| :--- | :--- | :--- |
| Copiar | `keyboard.hotkey` | `{"keys": ["ctrl", "c"]}` |
| Pegar | `keyboard.hotkey` | `{"keys": ["ctrl", "v"]}` |
| Cortar | `keyboard.hotkey` | `{"keys": ["ctrl", "x"]}` |
| Deshacer | `keyboard.hotkey` | `{"keys": ["ctrl", "z"]}` |
| Mostrar escritorio | `keyboard.hotkey` | `{"keys": ["win", "d"]}` |
| Aumentar volumen | `keyboard.press` | `{"key": "volumeup"}` |
| Disminuir volumen | `keyboard.press` | `{"key": "volumedown"}` |
| Abrir Bloc de notas | `application.launch` | `{"path": "notepad.exe"}` |
| Abrir VS Code | `application.launch` | `{"path": "Code.exe"}` |
| Abrir GitHub | `browser.open` | `{"url": "https://github.com"}` |
| Mensaje de diagnóstico | `debug.log` | `{"message": "POIDE Deck is alive!"}` |

El lanzamiento de aplicaciones requiere que el ejecutable
se encuentre instalado y pueda ser localizado por el sistema,
o que se configure mediante una ruta absoluta válida.

Las acciones de teclado interactúan con la aplicación que
tiene el foco activo y pueden depender del sistema operativo,
la distribución del teclado y el contexto de la aplicación.

Los usuarios pueden personalizar sus asignaciones sin
modificar el código fuente de Python ni el firmware del ESP32.

---

## Primeros pasos

<img align="right" src="assets/mascot/deck-user.png" width="200" alt="Mascota de POIDE utilizando el Deck">

POIDE Deck proporciona actualmente un prototipo de hardware
funcional, firmware para ESP32 y un motor configurable
de automatización de escritorio.

Durante la etapa actual de desarrollo, el núcleo de escritorio
se distribuye como código fuente de Python.

POIDE Deck Studio dispone de tres modalidades de ejecución:

- Aplicación instalada mediante el asistente de Windows.
- Distribución autónoma ejecutable.
- Ejecución desde el código fuente para desarrollo.

Las dos primeras modalidades incluyen Python, Qt y las
dependencias necesarias para ejecutar Studio.

### Requisitos previos

**Hardware:**

- Placa de desarrollo ESP32.
- Cable USB de datos.
- Hardware ensamblado según la documentación.
- Arduino IDE y paquete de soporte para placas ESP32,
  si es necesario instalar el firmware.

**Aplicación instalada o autónoma:**

- Windows 11 x64.
- Controladores USB serial correspondientes al dispositivo.
- No requiere instalar Python, Git ni PySide6.

**Ejecución desde el código fuente:**

- Windows 11.
- Python 3.11, siendo Python 3.11.9 la versión validada.
- Git.
- Controladores USB serial correspondientes.

<br clear="all">

### Instalación rápida de POIDE Deck Studio

Los instaladores de las versiones publicadas se distribuirán
mediante la sección de versiones del repositorio:

[GitHub Releases](https://github.com/Elluis9550/poide-deck/releases)

Una vez disponible el instalador correspondiente:

1. Descarga `POIDE-Deck-Setup.exe`.
2. Comprueba la integridad del archivo mediante SHA256.
3. Ejecuta el asistente de instalación.
4. Selecciona el idioma.
5. Revisa la licencia del proyecto.
6. Selecciona el directorio de instalación.
7. Configura los accesos directos deseados.
8. Completa la instalación.
9. Ejecuta POIDE Deck Studio.

El directorio de instalación predeterminado es:

```text
%LOCALAPPDATA%\Programs\POIDE Deck Studio
```

La instalación se realiza por usuario y no requiere
privilegios administrativos.

Los ejecutables del proyecto no disponen actualmente de
firma digital Authenticode. Comprueba siempre la procedencia
y la integridad del instalador antes de ejecutarlo.

### Ejecución autónoma

La distribución autónoma utiliza una estructura de directorio
que contiene el ejecutable y sus recursos internos:

```text
POIDE Deck Studio/
├── POIDE Deck Studio.exe
└── _internal/
```

La estructura completa debe conservarse al trasladar la
aplicación a otro directorio.

No es necesario instalar Python ni configurar manualmente
las bibliotecas de Qt.

### Primera sesión de Studio

1. Abre POIDE Deck Studio.
2. Conecta el dispositivo mediante USB.
3. Selecciona el puerto serial correspondiente.
4. Establece la conexión.
5. Espera a que el dispositivo alcance el estado `Ready`.
6. Configura y guarda un perfil personal.
7. Verifica la ejecución de una acción física.
8. Configura las preferencias de inicio y recuperación si lo deseas.

Studio también puede utilizarse sin un dispositivo conectado
para preparar y editar perfiles.

Las preferencias se almacenan independientemente del directorio
de instalación:

```text
%LOCALAPPDATA%\POIDE\POIDE Deck Studio\settings.json
```

### Documentación de instalación

- [Distribución autónoma](docs/distribution.md).
- [Instalador para Windows](docs/windows-installer.md).
- [Preferencias de Studio](docs/studio-settings.md).
- [Operación en segundo plano](docs/studio-background.md).
- [Conexión automática](docs/device-connection.md).

### Reproducción del hardware y ejecución desde código fuente

Los siguientes pasos describen el procedimiento de desarrollo,
reproducción del hardware y ejecución directa de los componentes
del proyecto.

### 1. Clonar el repositorio

```powershell
git clone https://github.com/Elluis9550/poide-deck.git
cd poide-deck
```

### 2. Ensamblar el hardware

Sigue las instrucciones de conexión disponibles en la
[documentación de hardware](docs/hardware.md).

Si ya dispones de un dispositivo POIDE Deck v0.4 funcional,
puedes continuar con la instalación del software de escritorio.

### 3. Cargar el firmware

Abre el siguiente archivo utilizando Arduino IDE:

```text
firmware/poide_deck/poide_deck.ino
```

Selecciona la placa ESP32 y el puerto serial correspondientes,
y posteriormente carga el firmware.

### 4. Probar el dispositivo

Abre el monitor serial de Arduino IDE y configura
la velocidad de transmisión en `115200` baudios.

Presiona un botón de acción para verificar que el
dispositivo genera un evento.

Ejemplo de salida:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[ACTION] ID: 02 | PAGE: 1 | SW: 2
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
```

Utiliza los botones de navegación para cambiar de página
y verifica que los indicadores LED se actualicen correctamente.

Cierra el monitor serial antes de iniciar POIDE Deck Core
para evitar conflictos de acceso al puerto.

Para más información, consulta la
[documentación del firmware](docs/firmware.md).

### 5. Instalar POIDE Deck Core

Desde la raíz del repositorio:

```powershell
cd core

python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install --upgrade pip

python -m pip install -r requirements.txt
```

El núcleo de escritorio utiliza las siguientes
dependencias externas:

- PySerial.
- PyAutoGUI.

### 6. Conectar y probar POIDE Deck

Conecta el ESP32 mediante un cable USB de datos.

Ejecuta el modo de demostración de diagnóstico:

```powershell
python main.py --demo
```

La aplicación busca automáticamente dispositivos
USB serial candidatos compatibles.

Si es necesario, especifica el puerto manualmente:

```powershell
python main.py --demo --port COM5
```

Reemplaza `COM5` por el puerto serial asignado a tu dispositivo.

Presiona el primer botón de acción de la página 1
para ejecutar la acción de demostración.

Ejemplo de salida de la aplicación:

```text
[INFO] [DEBUG ACTION] Hello from POIDE Deck!
[INFO] [EXECUTION] ID: 01 | SUCCESS | debug.log
```

Presiona `Ctrl+C` en la terminal para detener Core.

### 7. Crear una configuración personal

POIDE Deck incluye una plantilla pública de configuración.

Desde el directorio `core/`:

```powershell
if (-not (Test-Path .\config\config.json)) {
    Copy-Item .\config\config.example.json .\config\config.json
}
```

Este comando crea una configuración personal sin
sobrescribir una configuración previamente existente.

Inicia POIDE Deck Core:

```powershell
python main.py
```

Core carga automáticamente `config/config.json`
cuando el archivo existe.

Si el archivo no existe, Core inicia sin asignaciones
de acciones configuradas.

### 8. Explorar la configuración de ejemplo

También puedes cargar directamente la plantilla pública:

```powershell
python main.py --config config/config.example.json
```

La plantilla proporciona las siguientes asignaciones:

| Página | Interruptor | ID de acción | Comportamiento |
| :---: | :---: | :---: | :--- |
| 1 | SW1 | 01 | Abrir Bloc de notas |
| 1 | SW2 | 02 | Copiar |
| 1 | SW3 | 03 | Pegar |
| 1 | SW4 | 04 | Abrir el repositorio de POIDE Deck |
| 1 | SW5 | 05 | Disminuir volumen |
| 1 | SW6 | 06 | Aumentar volumen |
| 15 | SW6 | 90 | Registro de diagnóstico |

Los 83 espacios de acción restantes permanecen sin asignar.

Para consultar instrucciones adicionales:

- [Guía de primeros pasos](docs/getting-started.md).
- [Documentación de POIDE Deck Core](core/README.md).
- [Documentación del protocolo serial](docs/serial-protocol.md).

---

### 9. Ejecutar POIDE Deck Studio desde el código fuente

Desde la raíz del repositorio:

```powershell
py -3.11 -m venv studio/.venv
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements.txt
& .\studio\.venv\Scripts\python.exe studio/main.py
```

Configura una acción en el inspector y aplícala. Guarda o abre
un perfil JSON mediante la barra de herramientas. Actualiza la lista
de puertos, selecciona el dispositivo, pulsa Connect y espera Ready.

Los botones físicos ejecutan las acciones asignadas automáticamente
cuando el dispositivo está listo. La página de edición no cambia
la página física.

Cierra Core CLI o el monitor serial de Arduino antes de conectar
Studio al mismo puerto.

---

## Configuración JSON persistente

POIDE Deck Core separa las asignaciones de acciones
del código fuente de la aplicación.

Las configuraciones se almacenan como documentos JSON
mediante un esquema versionado.

### Ejemplo de configuración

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
            "action_id": 3,
            "action_type": "application.launch",
            "parameters": {
                "path": "notepad.exe",
                "args": []
            }
        },
        {
            "action_id": 4,
            "action_type": "browser.open",
            "parameters": {
                "url": "https://github.com"
            }
        }
    ]
}
```

### Archivos de configuración

| Archivo | Propósito |
| :--- | :--- |
| `core/config/config.example.json` | Plantilla pública de configuración |
| `core/config/config.json` | Configuración personal local |

La configuración personal se encuentra excluida de Git
mediante las reglas del archivo `.gitignore` del repositorio.

Los usuarios también pueden crear y cargar archivos
de configuración independientes.

### Comportamiento de la configuración

- La versión actual del esquema es `1`.
- Los identificadores de acción deben ser enteros entre 1 y 90.
- Cada identificador admite una única asignación.
- Se admiten configuraciones vacías y parciales.
- Los tipos de acciones deben estar registrados en el motor.
- Los parámetros deben superar la validación estructural
  y funcional correspondiente.
- Las configuraciones inválidas se rechazan antes de
  iniciar la comunicación serial.
- Las acciones no se ejecutan durante la carga
  de una configuración.
- Los cambios de configuración requieren reiniciar Core
  o cargar explícitamente la configuración mediante
  su interfaz de Python.

POIDE Deck Core incorpora un mecanismo de guardado
atómico de configuraciones para uso programático.

Studio permite editar visualmente y guardar perfiles JSON compatibles
con Core. Las asignaciones aplicadas surten efecto sin reiniciar Studio.

> **Nota de seguridad:** utiliza únicamente configuraciones
> que hayas creado o revisado. Una configuración válida
> puede iniciar aplicaciones, abrir sitios web y enviar
> entradas de teclado al sistema operativo anfitrión.
> La validación de configuraciones no constituye un
> entorno aislado de ejecución o sandbox.

---

## Interfaz de línea de comandos

POIDE Deck Core opera actualmente mediante una
interfaz de línea de comandos (CLI).

Todos los comandos siguientes se ejecutan desde
el directorio `core/`.

| Comando | Descripción |
| :--- | :--- |
| `python main.py` | Cargar la configuración predeterminada |
| `python main.py --config PATH` | Cargar una configuración personalizada |
| `python main.py --port COM5` | Seleccionar manualmente un puerto serial |
| `python main.py --demo` | Ejecutar la demostración de diagnóstico |
| `python main.py --demo-keyboard` | Ejecutar la demostración de teclado |
| `python main.py --demo-launcher` | Ejecutar la demostración de aplicaciones y navegador |
| `python main.py --help` | Mostrar los argumentos disponibles |

Las configuraciones personalizadas y los modos de
demostración son mutuamente excluyentes.

El argumento `--port` puede combinarse con cualquiera
de estos modos de ejecución.

Los modos de demostración ignoran la configuración
predeterminada y utilizan asignaciones temporales.

Para detener la aplicación, presiona `Ctrl+C`
en su terminal.

---

## Estructura del repositorio

```text
poide-deck/
├── assets/
│   ├── branding/
│   └── mascot/
├── core/
│   ├── config/
│   │   └── config.example.json
│   ├── poide_core/
│   │   ├── actions/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   ├── debug.py
│   │   │   ├── keyboard.py
│   │   │   └── launcher.py
│   │   ├── __init__.py
│   │   ├── action_engine.py
│   │   ├── action_models.py
│   │   ├── config_manager.py
│   │   ├── config_models.py
│   │   ├── core.py
│   │   ├── event_parser.py
│   │   ├── events.py
│   │   └── serial_manager.py
│   ├── tests/
│   ├── main.py
│   ├── README.md
│   ├── requirements.txt
│   └── requirements-dev.txt
├── docs/
│   ├── images/
│   ├── firmware.md
│   ├── getting-started.md
│   ├── hardware.md
│   └── serial-protocol.md
├── studio/
│   ├── poide_studio/
│   ├── tests/
│   ├── main.py
│   ├── pytest.ini
│   ├── requirements.txt
│   └── requirements-dev.txt
├── firmware/
│   └── poide_deck/
│       └── poide_deck.ino
├── .gitignore
├── AI-USAGE.md
├── BRANDING.md
├── CHANGELOG.md
├── LICENSE
├── LICENSING.md
├── README.md
└── README.es.md
```

| Directorio | Propósito |
| :--- | :--- |
| `assets/branding/` | Identidad visual oficial del proyecto |
| `assets/mascot/` | Ilustraciones de las mascotas de POIDE |
| `core/` | Software de automatización de escritorio |
| `core/config/` | Configuraciones locales y plantilla pública |
| `core/poide_core/` | Implementación del núcleo de escritorio |
| `core/poide_core/actions/` | Implementaciones de acciones integradas |
| `core/tests/` | Pruebas unitarias y de integración automatizadas |
| `studio/` | Aplicación gráfica, servicios y pruebas automatizadas |
| `docs/` | Documentación técnica |
| `docs/images/` | Fotografías del hardware y referencias visuales |
| `firmware/` | Código fuente del firmware ESP32 |

Los entornos virtuales locales, las cachés de Python,
las cachés de pruebas y la configuración personal
predeterminada se encuentran excluidos del repositorio público.

La estructura del repositorio continuará evolucionando
durante las siguientes fases.

---

## Pruebas y validación

POIDE Deck sigue un proceso de desarrollo incremental
respaldado por comprobaciones manuales, pruebas automatizadas
y pruebas de aceptación con hardware real.

Cada hito del núcleo de escritorio fue implementado
y validado antes de continuar con la siguiente etapa
de desarrollo.

### Suite de pruebas automatizadas

<table>
  <tr>
    <td align="center" width="25%">
      <h1>680</h1>
      Pruebas automatizadas aprobadas
    </td>
    <td align="center" width="25%">
      <h1>0</h1>
      Fallos en la ejecución final
    </td>
    <td align="center" width="25%">
      <h1>7/7</h1>
      Hitos de Core
    </td>
    <td align="center" width="25%">
      <h1>25/25</h1>
      Comprobaciones finales de aceptación física
    </td>
  </tr>
</table>

### Evolución de las pruebas durante la fase 03

| Hito | Nuevas pruebas | Pruebas acumuladas |
| :--- | ---: | ---: |
| Núcleo de escritorio en Python | 4 | 4 |
| Comunicación serial con el dispositivo | 15 | 19 |
| Interpretación y validación de eventos | 150 | 169 |
| Motor de ejecución de acciones | 94 | 263 |
| Atajos de teclado integrados | 107 | 370 |
| Lanzadores de aplicaciones y navegador | 143 | 513 |
| Configuración JSON persistente | 167 | 680 |

### Ejecutar las pruebas

Desde el directorio `core/`, utilizando el entorno
virtual de Python previamente configurado:

```powershell
python -m pip install -r requirements-dev.txt

python -m pytest -q
```

Resultado registrado de la regresión final:

```text
680 passed in 1.49s
```

**Fecha de validación:** 30 de noviembre de 2026.

**Entorno:** Windows 11, Python 3.11.9.

### Pruebas de Studio

La regresión final de la Fase 04 registró 338 pruebas
aprobadas de Studio y 680 pruebas aprobadas de Core.

Durante la Fase 05, Studio amplió su cobertura automatizada
para incluir operación en segundo plano, preferencias,
recuperación de sesión, conexión automática, empaquetado
e integración del instalador.

La última regresión integral registrada alcanzó:

| Componente | Pruebas aprobadas |
| :--- | ---: |
| POIDE Deck Core | 680 |
| POIDE Deck Studio | 794 |
| **Total** | **1474** |

Las pruebas existentes de Core permanecieron aprobadas
sin modificaciones en su código de producción.

Desde la raíz del repositorio, utilizando el entorno virtual de Studio:

```powershell
& .\studio\.venv\Scripts\python.exe -m pip install -r studio/requirements-dev.txt
& .\studio\.venv\Scripts\python.exe -m pytest -c studio/pytest.ini studio/tests -q
```

La verificación física incluyó los cinco tipos de acciones integradas,
la navegación, los cambios de perfil, la desconexión y la recuperación.

La aceptación final de la Fase 04 se completó satisfactoriamente:

- Core: 680/680 pruebas automatizadas aprobadas.
- Studio: 338/338 pruebas automatizadas aprobadas.
- Total acumulado: 1018/1018 pruebas automatizadas aprobadas.
- Aceptación física final: 21/21 comprobaciones aprobadas.
- Verificación de dependencias y compilación de Python aprobadas.

### Evolución de las pruebas durante la Fase 05

| Hito | Studio | Core | Total |
| :--- | ---: | ---: | ---: |
| Regresión final de la Fase 04 | 338 | 680 | 1018 |
| Operación en segundo plano | 391 | 680 | 1071 |
| Preferencias y persistencia de sesión | 683 | 680 | 1363 |
| Empaquetado autónomo | 727 | 680 | 1407 |
| Instalador para Windows | 794 | 680 | 1474 |

La última regresión integral también confirmó:

- Ausencia de dependencias incompatibles mediante `pip check`.
- Compilación satisfactoria de los módulos Python.
- Conservación del código de producción de Core y firmware.

### Validación de la distribución

La distribución fue evaluada mediante ejecución autónoma,
instalación local y entornos aislados de Windows Sandbox.

| Validación | Resultado |
| :--- | :---: |
| Instalación original en Windows Sandbox | 15/15 |
| Distribución mínima optimizada | 11/11 |
| Renderizado Direct3D y WARP | 2/2 |
| Instalador optimizado en Windows Sandbox | 10/10 |
| **Total** | **38/38** |

La validación en Windows Sandbox incluyó la instalación
sin conexión a Internet y sin un entorno Python preinstalado.

Las comprobaciones físicas del ESP32 fueron realizadas
en el equipo anfitrión. No se atribuyen a Windows Sandbox
pruebas de comunicación USB física.

### Optimización de la distribución

| Métrica | Original | Optimizada |
| :--- | ---: | ---: |
| Distribución autónoma | 427.54 MiB | 137.47 MiB |
| Instalador | 115.32 MiB | 33.55 MiB |
| Archivos de distribución | 2987 | 2161 |
| Tiempo de compilación del instalador | 80.24 s | 22.28 s |

La optimización redujo aproximadamente un 67.85 % el tamaño
de la distribución autónoma y un 70.91 % el tamaño
del instalador.

Los recursos gráficos, la ejecución de acciones y las funciones
principales de Studio se conservaron.

Consulta la [validación de distribución](docs/distribution-validation.md)
para conocer el alcance de las pruebas y las limitaciones registradas.

### Validación con hardware real

El núcleo de escritorio fue validado utilizando
el prototipo original POIDE Deck v0.4 Cardboard Edition.

Las comprobaciones de aceptación física incluyeron:

- Detección del dispositivo y comunicación serial.
- Recepción e interpretación de eventos del firmware.
- Navegación entre páginas e indicación binaria mediante LED.
- Pulsaciones individuales y combinaciones de teclado.
- Lanzamiento de aplicaciones y apertura del navegador.
- Carga de configuraciones persistentes.
- Modificaciones de configuración entre ejecuciones.
- Rechazo de configuraciones inválidas.
- Cierre controlado.
- Desconexión física y recuperación mediante una nueva sesión.

El último hito de configuración superó 25 de 25 comprobaciones
de aceptación física, según lo reportado por el mantenedor
del proyecto.

Las pruebas automatizadas utilizan conexiones seriales
simuladas e interacciones externas simuladas con el
sistema operativo cuando corresponde.

Los resultados reportados no representan una certificación
independiente, una evaluación formal de rendimiento
ni una medición completa de cobertura de código.

---

## Hoja de ruta de desarrollo

<img align="right" src="assets/mascot/success.png" width="180" alt="Mascota de POIDE celebrando">

### Fase 01 — Hardware y firmware

- [x] Reciclaje de hardware y recuperación de componentes
- [x] Integración de interruptores mecánicos
- [x] Sistema de navegación binaria mediante LED
- [x] Control antirrebote independiente de botones
- [x] Comunicación serial por USB
- [x] Prototipo funcional Cardboard Edition

### Fase 02 — Documentación y código abierto

- [x] Creación del repositorio público
- [x] Identidad visual institucional
- [x] Banner y logotipo oficiales
- [x] Colección de ilustraciones de mascotas
- [x] Documentación bilingüe
- [x] Documentación de hardware y firmware
- [x] Política de uso de identidad visual
- [x] Primera versión pública

<br clear="all">

### Fase 03 — POIDE Deck Core

- [x] Núcleo de escritorio en Python
- [x] Comunicación serial con el dispositivo
- [x] Interpretación y validación de eventos
- [x] Motor de ejecución de acciones
- [x] Atajos de teclado integrados
- [x] Lanzadores de aplicaciones y navegador
- [x] Configuración JSON persistente

### Fase 04 — POIDE Deck Studio

- [x] Interfaz gráfica de escritorio
- [x] Asignación visual de acciones
- [x] Configuración persistente y gestión de perfiles
- [x] Conexión del dispositivo e integración serial
- [x] Ejecución de acciones
- [x] Integración final y lanzamiento

### Fase 05 — Distribución y expansión

- [x] Ejecución en segundo plano e integración con la bandeja del sistema
- [x] Configuración de la aplicación y persistencia de sesión
- [x] Empaquetado de la aplicación autónoma
- [x] Instalador para Windows
- [x] Validación de la distribución
- [x] Lanzamiento y distribución

**Estado:** Completada.

### Estado actual del desarrollo

| Fase | Estado |
| :--- | :--- |
| Fase 01 — Hardware y firmware | Completada |
| Fase 02 — Documentación y código abierto | Completada |
| Fase 03 — POIDE Deck Core | Completada |
| Fase 04 — POIDE Deck Studio | Completada |
| Fase 05 — Distribución y expansión | Completada |

### Evolución del roadmap

El roadmap de desarrollo fue revisado el 10 de diciembre
de 2026, tras la finalización de POIDE Deck Studio v0.1.0.

Varios objetivos originalmente previstos para la Fase 05
fueron incorporados durante fases anteriores, incluyendo
las pruebas automatizadas y la extensibilidad de acciones.

La Fase 05 estableció la operación autónoma de escritorio,
la persistencia de preferencias, la recuperación automática
del dispositivo, el empaquetado independiente y la distribución
mediante un instalador para Windows.

La validación técnica de estos componentes fue completada.

El cierre documental y la preparación de la publicación
definitiva permanecen separados de la implementación completada.

Las acciones adicionales y la ampliación de la extensibilidad
permanecen previstas para fases posteriores de desarrollo.

La retroalimentación de la comunidad continúa durante
todo el desarrollo del proyecto.

---

## Limitaciones conocidas

POIDE Deck continúa siendo un proyecto experimental
de código abierto en desarrollo activo.

Las limitaciones actuales incluyen:

- Windows 11 es la única plataforma de escritorio validada.
- POIDE Deck Core requiere un entorno de Python.
- La distribución autónoma y el instalador están dirigidos
  a Windows x64.
- Los ejecutables propios del proyecto no disponen actualmente
  de firma digital Authenticode.
- La detección del dispositivo requiere los controladores USB
  serial correspondientes.
- La reconexión automática requiere una identidad USB reconocible
  y una configuración compatible.
- La validación en Windows Sandbox no sustituye las pruebas
  físicas en equipos independientes.
- La compatibilidad con configuraciones gráficas y hardware
  adicionales requiere validación complementaria.
- La detección de candidatos USB serial no autentica
  el dispositivo.
- Core CLI ejecuta acciones de forma síncrona; Studio utiliza un
  trabajador en segundo plano con una cola limitada.
- No existe recarga automática de archivos JSON modificados externamente.
- No existe un mecanismo de migración entre versiones
  del esquema de configuración.
- No existe firma ni cifrado integrado de configuraciones.
- No existe un sandbox para la ejecución de acciones.
- No se ha realizado una medición formal de cobertura de código.
- No se han realizado pruebas formales de rendimiento o estrés.

Los resultados del lanzamiento de aplicaciones y las
interacciones de teclado pueden depender del entorno
del sistema operativo.

El reemplazo atómico de configuraciones reduce el riesgo
de archivos parcialmente escritos, pero no garantiza una
durabilidad absoluta ante cortes eléctricos o modificaciones
concurrentes.

Estas limitaciones serán evaluadas conforme el proyecto
continúe evolucionando.

---

## Solución de problemas

<img align="right" src="assets/mascot/debugger.png" width="180" alt="Mascota de POIDE depurando hardware">

### Hardware y firmware

| Problema | Posible solución |
| :--- | :--- |
| No se detecta el ESP32 | Comprueba el cable USB y los controladores del puerto serial |
| No hay salida serial | Verifica el puerto seleccionado y la velocidad de 115200 baudios |
| Un botón no responde | Revisa las conexiones, las asignaciones GPIO y las soldaduras |
| Eventos de botón inesperados | Inspecciona las conexiones y la configuración antirrebote |
| Indicación LED incorrecta | Verifica la polaridad de los LED y las asignaciones GPIO |
| Error al cargar el firmware | Comprueba la placa seleccionada y el modo de arranque |

### Software de escritorio

| Problema | Posible solución |
| :--- | :--- |
| Python no está disponible | Utiliza Studio instalado o instala Python si ejecutas el código fuente |
| Faltan dependencias de Python | Activa el entorno virtual e instala las dependencias |
| No se detecta un dispositivo compatible | Comprueba la conexión o especifica `--port` manualmente |
| Acceso denegado al puerto serial | Cierra el monitor serial de Arduino y otras aplicaciones seriales |
| Error de configuración | Verifica la sintaxis JSON, la versión del esquema y los parámetros |
| Acción sin asignación | Agrega una asignación al identificador de acción correspondiente |
| No se puede iniciar una aplicación | Verifica la ruta o disponibilidad del ejecutable |
| Un atajo de teclado no funciona | Comprueba la aplicación con el foco activo y el contexto del teclado |
| Dispositivo desconectado | Studio: verifica la reconexión automática o conecta manualmente; Core CLI: reconecta y reinicia |
| Se activa la protección failsafe del teclado | Aleja el cursor de la esquina de la pantalla y vuelve a intentarlo |

Para información detallada, consulta:

- [Documentación de hardware](docs/hardware.md).
- [Documentación del firmware](docs/firmware.md).
- [Guía de primeros pasos](docs/getting-started.md).
- [Documentación de Core](core/README.md).

<br clear="all">

---

## Preguntas frecuentes

<img align="right" src="assets/mascot/question.png" width="160" alt="Mascota curiosa de POIDE">

### ¿Por qué POIDE Deck utiliza LED binarios?

La representación binaria permite mostrar 15 páginas
de navegación utilizables mediante cuatro LED,
sin necesidad de una pantalla.

### ¿Por qué la carcasa es de cartón?

Cardboard Edition fue diseñada como un prototipo
experimental accesible que utiliza materiales reciclados.

### ¿Necesito volver a cargar el firmware del ESP32 para cambiar una acción?

No. Las asignaciones de acciones son administradas por
POIDE Deck Core mediante archivos JSON locales.

El ESP32 únicamente transmite eventos de entrada física
e identificadores de acción relacionados con la automatización,
además de sus mensajes de navegación, estado y diagnóstico.

### ¿Puedo construir mi propio POIDE Deck?

Sí. El proyecto proporciona firmware, software de escritorio
y documentación de código abierto para construcciones
de hardware independientes.

### ¿La automatización de escritorio está disponible actualmente?

Sí. POIDE Deck Core v0.1.0 admite acciones de teclado,
lanzamiento de aplicaciones, apertura del navegador,
registro de diagnóstico y configuración JSON persistente.

### ¿POIDE Deck dispone de una interfaz gráfica?

Sí. Studio v0.1.0 permite configurar visualmente los 90 espacios,
gestionar perfiles JSON, conectar el dispositivo y ejecutar acciones
desde los botones físicos. Core conserva su interfaz de línea de comandos.

### ¿Necesito Python para utilizar Studio?

No. La aplicación autónoma y el instalador incluyen
el entorno de ejecución y las dependencias necesarias.

Python únicamente es necesario para ejecutar el código
fuente o trabajar directamente con POIDE Deck Core.

### ¿Puede Studio funcionar con su ventana cerrada?

Sí. Cuando la integración con la bandeja del sistema
está disponible, Studio puede ocultar su ventana y
continuar ejecutando las acciones del dispositivo.

Para finalizar completamente la aplicación se utiliza
la opción de salida de la bandeja.

### ¿Puede Studio iniciarse automáticamente con Windows?

Sí. Esta función puede habilitarse o deshabilitarse
desde las preferencias de la aplicación.

También es posible configurar el inicio en segundo plano
sin mostrar la ventana principal.

### ¿Studio puede reconectar automáticamente el dispositivo?

Sí. La recuperación automática puede habilitarse desde
las preferencias de Studio.

La aplicación utiliza la identidad USB conocida del dispositivo
para evitar conexiones ambiguas y respeta las desconexiones
intencionales realizadas por el usuario.

### ¿Desinstalar Studio elimina mis perfiles personales?

No, siempre que los perfiles estén almacenados fuera
del directorio de instalación.

El desinstalador conserva los archivos personales y las
preferencias de aplicación almacenadas por separado.

### ¿Puedo configurar los 90 espacios de acción?

Sí. El formato de configuración JSON admite hasta
90 asignaciones de acciones únicas.

Los usuarios también pueden dejar cualquier cantidad
de espacios sin asignar.

### ¿POIDE Deck es compatible con Linux o macOS?

Windows 11 es actualmente la única plataforma validada.

La compatibilidad con Linux se considera un futuro
trabajo complementario. macOS no ha sido validado.

### ¿POIDE Deck requiere una conexión a Internet?

Los mecanismos de comunicación serial, automatización
de teclado, lanzamiento de aplicaciones locales y
configuración funcionan localmente.

La instalación de la distribución autónoma de Studio
ha sido validada sin conexión a Internet.

Puede requerirse acceso a Internet para descargar el
instalador, obtener dependencias de desarrollo, instalar
controladores o ejecutar acciones relacionadas con
recursos en línea.

### ¿Puedo crear mis propios tipos de acciones?

Sí. El motor de acciones proporciona un contrato común
denominado BaseAction que los desarrolladores pueden
extender mediante implementaciones adicionales.

Los nuevos tipos de acciones requieren desarrollo
en Python y su registro explícito en la aplicación.

La carga dinámica de plugins de terceros no se
encuentra implementada actualmente.

### ¿Son seguras las configuraciones de otros usuarios?

No necesariamente. Las configuraciones pueden definir
acciones que inicien programas, envíen entradas
de teclado o abran sitios web.

Utiliza únicamente configuraciones confiables
que hayas revisado previamente.

<br clear="all">

---

## Documentación

| Documento | Descripción |
| :--- | :--- |
| [Primeros pasos](docs/getting-started.md) | Instalación y configuración inicial |
| [Documentación de hardware](docs/hardware.md) | Componentes, conexiones y asignaciones GPIO |
| [Documentación del firmware](docs/firmware.md) | Implementación y comportamiento del firmware |
| [Protocolo serial](docs/serial-protocol.md) | Formato de comunicación y eventos del dispositivo |
| [POIDE Deck Core](core/README.md) | Documentación del software de escritorio |
| [Registro de cambios](CHANGELOG.md) | Historial de desarrollo del proyecto |
| [Declaración de uso de IA](AI-USAGE.md) | Transparencia sobre el desarrollo asistido por IA |
| [Licenciamiento del proyecto](LICENSING.md) | Alcance y condiciones de licenciamiento |
| [Política de marca](BRANDING.md) | Identidad del proyecto y lineamientos de marca |


### Documentación técnica de Studio

| Documento | Descripción |
| :--- | :--- |
| [POIDE Deck Studio](studio/README.md) | Descripción de la aplicación y entorno de desarrollo |
| [Guía de usuario de Studio](docs/studio.md) | Configuración gráfica y operación cotidiana |
| [Arquitectura de Studio](docs/studio-architecture.md) | Arquitectura de la aplicación e integración con Core |
| [Interfaz de Studio](docs/studio-interface.md) | Interfaz gráfica y modelo de interacción |
| [Perfiles de Studio](docs/studio-profiles.md) | Gestión de perfiles y configuración persistente |
| [Integración del dispositivo](docs/studio-device.md) | Conexión serial y sincronización del dispositivo físico |
| [Ejecución de acciones](docs/studio-runtime.md) | Ejecución automática y ciclo de vida del runtime |
| [Operación en segundo plano](docs/studio-background.md) | Bandeja del sistema, instancia única y ciclo de vida |
| [Preferencias de Studio](docs/studio-settings.md) | Configuración persistente y recuperación de sesión |
| [Conexión del dispositivo](docs/device-connection.md) | Conexión y reconexión automáticas |
| [Pruebas y aseguramiento de calidad](docs/testing.md) | Pruebas automatizadas y aceptación física |
| [Solución de problemas](docs/troubleshooting.md) | Procedimientos de diagnóstico y recuperación |

### Documentación de distribución e instalación

| Documento | Descripción |
| :--- | :--- |
| [Distribución autónoma](docs/distribution.md) | Empaquetado, recursos y dependencias |
| [Instalador para Windows](docs/windows-installer.md) | Instalación, actualización y desinstalación |
| [Validación de distribución](docs/distribution-validation.md) | Pruebas, optimización y resultados |
| [Licencias del proyecto](LICENSING.md) | Política de licenciamiento y distribución |
| [Avisos de terceros](licenses/THIRD-PARTY-NOTICES.md) | Componentes y licencias de terceros |
| [Documentación LGPL de Qt](licenses/QT-LGPL-COMPLIANCE.md) | Disponibilidad del código fuente y reemplazo de bibliotecas |

### Documentación técnica de Core

Los siguientes documentos proporcionan referencias
técnicas y operativas detalladas de POIDE Deck Core v0.1.0.

| Documento | Descripción |
| :--- | :--- |
| [Arquitectura de Core](docs/core-architecture.md) | Arquitectura de software, responsabilidades de los componentes, decisiones de diseño y flujo interno de ejecución. |
| [Configuración persistente](docs/configuration.md) | Esquema JSON, validación de configuraciones, persistencia y gestión de asignaciones. |
| [Motor de ejecución y acciones integradas](docs/actions.md) | Catálogo de acciones, contratos de parámetros, comportamiento de ejecución y extensibilidad. |
| [Interfaz de línea de comandos](docs/cli.md) | Argumentos disponibles, modos de ejecución, selección del puerto serial y ciclo de vida de la aplicación. |
| [Pruebas y aseguramiento de calidad](docs/testing.md) | Pruebas automatizadas, resultados de regresión, aceptación física y metodología de validación. |
| [Solución de problemas](docs/troubleshooting.md) | Procedimientos de diagnóstico, limitaciones conocidas, incidencias de desarrollo y estrategias de recuperación. |

Estos documentos describen la implementación completada
durante la Fase 03 — POIDE Deck Core.

**Nota:** La documentación técnica especializada se
encuentra actualmente disponible en inglés.


---

## Contribuciones

<img align="right" src="assets/mascot/happy.png" width="180" alt="Mascota feliz de POIDE">

En POIDE creemos que construir tecnología también es
una oportunidad para aprender, experimentar y compartir
conocimiento.

POIDE Deck da la bienvenida a desarrolladores, estudiantes,
entusiastas de la electrónica, makers y cualquier persona
interesada en explorar la automatización programable
y el reciclaje de hardware.

Las contribuciones pueden incluir:

- Mejoras del firmware.
- Desarrollo de software de escritorio.
- Nuevas implementaciones de acciones.
- Pruebas automatizadas y pruebas de regresión.
- Reportes de errores y sugerencias de funcionalidades.
- Diseños alternativos de hardware.
- Documentación técnica y recursos educativos.
- Traducciones.
- Pruebas, experimentación y retroalimentación.

Para contribuir:

1. Realiza un fork del repositorio.
2. Crea una rama para tu contribución.
3. Implementa, prueba y documenta tus cambios.
4. Ejecuta las pruebas automatizadas correspondientes.
5. Envía un pull request.

Animamos a los colaboradores a explicar no solamente
qué cambiaron, sino también por qué y cómo funciona.

Las contribuciones de software deben preservar la separación
entre la comunicación con el hardware, la interpretación de
eventos, la gestión de configuraciones y la ejecución de acciones.

Los colaboradores también deben evitar publicar configuraciones
personales, rutas privadas de ejecutables o información
local sensible.

Cada contribución ayuda a mejorar el proyecto mientras
construimos conocimiento del que otros pueden aprender
y que pueden reproducir y ampliar.

**Construir. Aprender. Documentar. Compartir.**

<br clear="all">

---

## Desarrollo asistido por inteligencia artificial

POIDE Deck se desarrolla mediante un proceso colaborativo
entre el mantenedor del proyecto y herramientas
de inteligencia artificial.

Las herramientas de IA han sido utilizadas como apoyo para:

- Propuestas de arquitectura de software.
- Generación de código del firmware y del software de escritorio.
- Diseño e implementación de pruebas.
- Explicaciones técnicas.
- Documentación y traducciones.
- Generación de recursos visuales.
- Diagnóstico de problemas y asistencia durante el desarrollo.

El mantenedor define la dirección del proyecto, aprueba
las decisiones técnicas, integra las implementaciones,
ensambla el hardware y realiza las validaciones locales
del software y del dispositivo físico.

Los materiales generados y asistidos mediante IA se
documentan de acuerdo con las políticas de transparencia
del proyecto.

La asistencia mediante inteligencia artificial no constituye
una certificación independiente de calidad, seguridad
o autoría del software.

Para más información, consulta la
[declaración de uso de IA](AI-USAGE.md).

---

## Licencia

POIDE Deck adopta un modelo de licenciamiento que
fomenta el desarrollo de código abierto y el
intercambio de conocimiento.

| Recurso | Licencia o política |
| :--- | :--- |
| Código fuente del firmware y del software de escritorio | [Licencia MIT](LICENSE) |
| Documentación técnica | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Identidad y recursos visuales | [Política de marca](BRANDING.md) |
| Materiales asistidos por IA | [Declaración de uso de IA](AI-USAGE.md) |

Los permisos de licenciamiento se aplican únicamente
a los derechos que los colaboradores estén legalmente
facultados para conceder.

Las dependencias de terceros permanecen sujetas
a sus respectivas licencias.

Para más información, consulta el
[licenciamiento del proyecto](LICENSING.md).

---

### Distribución de componentes de terceros

La distribución de Studio incorpora los avisos de terceros,
materiales de atribución y textos de licencia recopilados
durante la preparación de la distribución.

Los materiales correspondientes al código fuente de Qt,
PySide6 y Shiboken6 han sido recopilados para acompañar
las distribuciones públicas aplicables.

Consulta:

- [Política de licenciamiento](LICENSING.md).
- [Avisos de terceros](licenses/THIRD-PARTY-NOTICES.md).
- [Documentación LGPL de Qt](licenses/QT-LGPL-COMPLIANCE.md).

---

## Acerca de POIDE

<div align="center">

  <img src="assets/branding/logo-poide.png"
       width="220"
       alt="POIDE">

  <p>
    POIDE es una iniciativa tecnológica independiente
    con sede en Colombia, enfocada en el desarrollo de software,
    productos tecnológicos, investigación y divulgación
    del conocimiento.
  </p>

  <p>
    Nuestro trabajo se fundamenta en tres pilares
    complementarios: servicios, productos y conocimiento.
  </p>

  <p>
    Creemos que la tecnología no solo debe resolver
    problemas reales, sino también crear oportunidades
    para aprender, experimentar, documentar y compartir
    conocimiento.
  </p>

  <p>
    POIDE Deck forma parte de nuestros esfuerzos de
    investigación y experimentación de código abierto,
    explorando el reciclaje de hardware, la ingeniería
    de software y la automatización programable.
  </p>

  <p>
    <strong>Construir tecnología. Compartir conocimiento.</strong>
  </p>

  <sub>Diseñado y desarrollado en Colombia.</sub>

</div>
