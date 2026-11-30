<div align="center">
  <img src="assets/branding/banner.jpg" alt="POIDE Deck" width="100%">
  <br>
  <img src="https://img.shields.io/badge/Firmware-v0.4-C27850?style=for-the-badge">
  <img src="https://img.shields.io/badge/Hardware-ESP32-C38B68?style=for-the-badge&logo=espressif&logoColor=white">
  <img src="https://img.shields.io/badge/License-MIT-E5BA99?style=for-the-badge">
  <img src="https://img.shields.io/badge/Status-In_Development-C27850?style=for-the-badge">
  <p><a href="README.md">English</a> | <strong>Español</strong></p>
</div>

---

## ¿Qué es POIDE Deck?

<img align="right" src="assets/mascot/welcome.png" width="180" alt="Mascota de POIDE dando la bienvenida">

**POIDE Deck** es un controlador de macros programable de código abierto, basado en ESP32 y construido con hardware reciclado.

El proyecto explora cómo los componentes electrónicos asequibles y el software de código abierto pueden transformar las interacciones físicas cotidianas en automatizaciones digitales personalizables.

Nacido como un prototipo experimental de cartón, POIDE Deck busca ofrecer una alternativa accesible y extensible a los controladores de macros comerciales.

<br clear="all">

---

## Características principales

<table>
  <tr>
    <td align="center" width="25%"><h1>8</h1>Interruptores mecánicos</td>
    <td align="center" width="25%"><h1>15</h1>Páginas de navegación</td>
    <td align="center" width="25%"><h1>90</h1>Espacios de acción</td>
    <td align="center" width="25%"><h1>4</h1>Indicadores LED binarios</td>
  </tr>
</table>

### Funcionalidades implementadas

- Controlador de hardware basado en ESP32.
- Ocho interruptores mecánicos reciclados.
- Seis botones de acción y dos de navegación.
- Quince páginas seleccionables.
- Indicación binaria de página de cuatro bits.
- Control antirrebote independiente por software.
- Comunicación serial por USB.
- Noventa identificadores de acción únicos.

### Funcionalidades de software previstas

- Asignación personalizable de acciones.
- Atajos de teclado integrados.
- Apertura del navegador predeterminado.
- Apertura de Visual Studio Code.
- Lanzamiento de aplicaciones.
- Configuración local persistente.
- Interfaz de escritorio POIDE Deck Studio.

---

## Hardware y Cardboard Edition

<img align="right" src="assets/mascot/engineer.png" width="200" alt="Mascota de ingeniería de hardware de POIDE">

POIDE Deck comenzó como un experimento de reciclaje de hardware, electrónica y automatización programable.

El primer prototipo funcional, conocido como **Cardboard Edition**, fue ensamblado utilizando interruptores recuperados de un teclado mecánico, una placa de desarrollo ESP32 y una carcasa de cartón elaborada a mano.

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
  <img src="docs/images/cardboard-edition.jpg" width="65%" alt="Prototipo POIDE Deck Cardboard Edition">
  <p><em>POIDE Deck v0.4 — Cardboard Edition</em></p>
</div>

Para consultar los diagramas de conexión y las asignaciones GPIO, véase la [documentación de hardware](docs/hardware.md).

---

## Sistema de navegación binaria

POIDE Deck utiliza cuatro LED para representar la página activa como un número binario de cuatro bits, eliminando la necesidad de una pantalla dedicada.

Dos interruptores mecánicos permiten navegar entre las 15 páginas disponibles.

| Página | LED 8 | LED 4 | LED 2 | LED 1 | Binario |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | ⚫ | ⚫ | ⚫ | 🔴 | `0001` |
| 2 | ⚫ | ⚫ | 🔴 | ⚫ | `0010` |
| 3 | ⚫ | ⚫ | 🔴 | 🔴 | `0011` |
| 4 | ⚫ | 🔴 | ⚫ | ⚫ | `0100` |
| 5 | ⚫ | 🔴 | ⚫ | 🔴 | `0101` |
| 6 | ⚫ | 🔴 | 🔴 | ⚫ | `0110` |
| 7 | ⚫ | 🔴 | 🔴 | 🔴 | `0111` |
| 8 | 🔴 | ⚫ | ⚫ | ⚫ | `1000` |
| 9 | 🔴 | ⚫ | ⚫ | 🔴 | `1001` |
| 10 | 🔴 | ⚫ | 🔴 | ⚫ | `1010` |
| 11 | 🔴 | ⚫ | 🔴 | 🔴 | `1011` |
| 12 | 🔴 | 🔴 | ⚫ | ⚫ | `1100` |
| 13 | 🔴 | 🔴 | ⚫ | 🔴 | `1101` |
| 14 | 🔴 | 🔴 | 🔴 | ⚫ | `1110` |
| 15 | 🔴 | 🔴 | 🔴 | 🔴 | `1111` |

El estado binario `0000` está reservado intencionalmente y no se utiliza como página de navegación.

### Identificación de acciones

Cada página contiene seis espacios de acción.

El firmware calcula un identificador de acción único mediante:

```text
ID de acción = (Página - 1) × 6 + Botón
```

Esto proporciona un total de:

**15 páginas × 6 botones = 90 espacios de acción únicos.**

La navegación es circular: avanzar desde la página 15 retorna a la página 1 y retroceder desde la página 1 retorna a la página 15.

---

## Arquitectura de software

<img align="right" src="assets/mascot/developer.png" width="200" alt="Mascota desarrolladora de software de POIDE">

POIDE Deck sigue una arquitectura modular que separa la detección de entradas físicas de la ejecución de acciones por software.

El ESP32 se encarga de detectar las pulsaciones, gestionar las páginas de navegación y transmitir identificadores de acción mediante una conexión serial USB.

El software de escritorio previsto interpretará estos eventos y ejecutará las acciones asignadas por el usuario.

<br clear="all">

### Vista general de la arquitectura

```mermaid
flowchart TD
    A[Hardware POIDE Deck] --> B[Serial USB]
    B --> C[POIDE Deck Core]
    C --> D[Motor de acciones]
    D --> E[Lanzador de aplicaciones]
    D --> F[Atajos de teclado]
    D --> G[Lanzador del navegador]
    H[POIDE Deck Studio] --> I[Configuración local]
    I --> D
```

### Tecnologías utilizadas

| Capa | Tecnología | Estado |
| :--- | :--- | :--- |
| Hardware | ESP32 | Implementado |
| Firmware | C++ / Arduino | Implementado |
| Comunicación | Serial USB | Implementado |
| Núcleo de escritorio | Python | Previsto |
| Configuración | JSON | Previsto |
| Interfaz de escritorio | POIDE Deck Studio | Previsto |

### Acciones integradas previstas

| Acción | Descripción |
| :--- | :--- |
| Abrir VS Code | Iniciar Visual Studio Code |
| Abrir navegador | Iniciar el navegador web predeterminado |
| Copiar | Ejecutar Ctrl + C |
| Pegar | Ejecutar Ctrl + V |
| Cortar | Ejecutar Ctrl + X |
| Deshacer | Ejecutar Ctrl + Z |
| Abrir aplicación | Iniciar una aplicación configurada |
| Abrir URL | Abrir un sitio web configurado |

La arquitectura está diseñada para permitir personalizar las asignaciones de acciones sin modificar ni volver a cargar el firmware.

---

## Primeros pasos

<img align="right" src="assets/mascot/deck-user.png" width="200" alt="Mascota de POIDE utilizando el Deck">

La versión actual de POIDE Deck proporciona un prototipo de hardware y un firmware funcionales.

El software de automatización de escritorio se encuentra en desarrollo.

### Requisitos previos

- Placa de desarrollo ESP32.
- Arduino IDE.
- Paquete de soporte para placas ESP32.
- Cable USB de datos.
- Hardware ensamblado según la documentación.

<br clear="all">

### 1. Clonar el repositorio

```bash
git clone https://github.com/Elluis9550/poide-deck.git
cd poide-deck
```

### 2. Ensamblar el hardware

Sigue las instrucciones de conexión disponibles en la [documentación de hardware](docs/hardware.md).

### 3. Cargar el firmware

Abre el siguiente archivo utilizando Arduino IDE:

```text
firmware/poide_deck/poide_deck.ino
```

Selecciona la placa ESP32 y el puerto serial correspondientes y carga el firmware.

### 4. Probar el dispositivo

Abre el monitor serial de Arduino IDE y configura la velocidad de transmisión en `115200` baudios.

Presiona un botón de acción para verificar que el dispositivo genera un evento.

Ejemplo de salida:

```text
[ACTION] ID: 01 | PAGE: 1 | SW: 1
[ACTION] ID: 02 | PAGE: 1 | SW: 2
[NAV] PREV
[PAGE] 15/15 | BIN: 1111
```

Utiliza los botones de navegación para cambiar de página y verifica que los indicadores LED se actualicen correctamente.

Para más información, consulta la [documentación del firmware](docs/firmware.md).

---

## Estructura del repositorio

```text
poide-deck/
├── assets/
│   ├── branding/
│   └── mascot/
├── docs/
│   ├── images/
│   ├── firmware.md
│   └── hardware.md
├── firmware/
│   └── poide_deck/
│       └── poide_deck.ino
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── README.md
└── README.es.md
```

| Directorio | Propósito |
| :--- | :--- |
| `assets/branding/` | Identidad visual oficial del proyecto |
| `assets/mascot/` | Ilustraciones de las mascotas de POIDE |
| `docs/` | Documentación técnica |
| `docs/images/` | Fotografías del hardware y referencias visuales |
| `firmware/` | Código fuente del firmware ESP32 |

La estructura del repositorio evolucionará a medida que se implementen el software de escritorio y las funcionalidades adicionales.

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
- [ ] Documentación bilingüe
- [ ] Documentación de hardware y firmware
- [ ] Política de uso de identidad visual
- [ ] Primera versión pública

<br clear="all">

### Fase 03 — POIDE Deck Core

- [ ] Núcleo de escritorio en Python
- [ ] Comunicación serial con el dispositivo
- [ ] Interpretación y validación de eventos
- [ ] Motor de ejecución de acciones
- [ ] Atajos de teclado integrados
- [ ] Lanzadores de aplicaciones y navegador
- [ ] Configuración JSON persistente

### Fase 04 — POIDE Deck Studio

- [ ] Interfaz gráfica de escritorio
- [ ] Asignación visual de acciones
- [ ] Gestión de páginas y botones
- [ ] Gestión de la conexión del dispositivo
- [ ] Importación y exportación de configuraciones
- [ ] Perfiles de usuario

### Fase 05 — Distribución y expansión

- [ ] Empaquetado de la aplicación de escritorio
- [ ] Instalación y distribución
- [ ] Pruebas automatizadas
- [ ] Retroalimentación de la comunidad
- [ ] Acciones integradas adicionales
- [ ] Arquitectura de acciones extensible

---

## Solución de problemas

<img align="right" src="assets/mascot/debugger.png" width="180" alt="Mascota de POIDE depurando hardware">

| Problema | Posible solución |
| :--- | :--- |
| No se detecta el ESP32 | Comprueba el cable USB y los controladores del puerto serial |
| No hay salida serial | Verifica el puerto seleccionado y la velocidad de 115200 baudios |
| Un botón no responde | Revisa las conexiones, las asignaciones GPIO y las soldaduras |
| Eventos de botón inesperados | Inspecciona las conexiones y la configuración antirrebote |
| Indicación LED incorrecta | Verifica la polaridad de los LED y las asignaciones GPIO |
| Error al cargar el firmware | Comprueba la placa seleccionada y el modo de arranque |

Para información detallada, consulta la [documentación de hardware](docs/hardware.md) y la [documentación del firmware](docs/firmware.md).

<br clear="all">

## Preguntas frecuentes

<img align="right" src="assets/mascot/question.png" width="160" alt="Mascota curiosa de POIDE">

### ¿Por qué POIDE Deck utiliza LED binarios?

La representación binaria permite mostrar 15 páginas de navegación utilizables mediante cuatro LED, sin necesidad de una pantalla.

### ¿Por qué la carcasa es de cartón?

Cardboard Edition fue diseñada como un prototipo experimental accesible que utiliza materiales reciclados.

### ¿Necesito volver a cargar el firmware del ESP32 para cambiar una acción?

El software de escritorio previsto permitirá modificar las asignaciones de acciones sin volver a cargar el firmware.

### ¿Puedo construir mi propio POIDE Deck?

Sí. El proyecto busca proporcionar firmware de código abierto y documentación para construcciones de hardware independientes.

### ¿La automatización de escritorio está disponible actualmente?

Todavía no. El hardware y el firmware son funcionales, mientras que el software de escritorio continúa en desarrollo.

<br clear="all">

---

## Contribuciones

<img align="right" src="assets/mascot/happy.png" width="180" alt="Mascota feliz de POIDE">

En POIDE creemos que construir tecnología también es una oportunidad para aprender, experimentar y compartir conocimiento.

POIDE Deck da la bienvenida a desarrolladores, estudiantes, entusiastas de la electrónica, makers y cualquier persona interesada en explorar la automatización programable y el reciclaje de hardware.

Las contribuciones pueden incluir:

- Mejoras del firmware.
- Desarrollo de software.
- Reportes de errores y sugerencias de funcionalidades.
- Diseños alternativos de hardware.
- Documentación técnica y recursos educativos.
- Traducciones.
- Pruebas, experimentación y retroalimentación.

Para contribuir:

1. Realiza un fork del repositorio.
2. Crea una rama para tu contribución.
3. Implementa, prueba y documenta tus cambios.
4. Envía un pull request.

Animamos a los colaboradores a explicar no solo qué cambiaron, sino también por qué y cómo funciona.

Cada contribución ayuda a mejorar el proyecto mientras construimos conocimiento del que otros pueden aprender y que pueden reproducir y ampliar.

**Construir. Aprender. Documentar. Compartir.**

<br clear="all">

---


## Licencia

POIDE Deck adopta un modelo de licenciamiento que
fomenta el desarrollo de código abierto y el
intercambio de conocimiento.

| Recurso | Licencia o política |
| :--- | :--- |
| Código fuente | [Licencia MIT](LICENSE) |
| Documentación técnica | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| Identidad y recursos visuales | [Política de marca](BRANDING.md) |
| Materiales asistidos por IA | [Declaración de uso de IA](AI-USAGE.md) |

Los permisos de licenciamiento se aplican únicamente
a los derechos que los colaboradores estén legalmente
facultados para conceder.

Para más información, consulta [Licenciamiento del proyecto](LICENSING.md).
iciones de licenciamiento de estos recursos visuales se encuentran en revisión.

---

## Acerca de POIDE

<div align="center">
  <img src="assets/branding/logo-poide.png" width="220" alt="POIDE">
  <p>POIDE es una iniciativa tecnológica independiente con sede en Colombia, enfocada en el desarrollo de software, productos tecnológicos, investigación y divulgación del conocimiento.</p>
  <p>Nuestro trabajo se fundamenta en tres pilares complementarios: servicios, productos y conocimiento.</p>
  <p>Creemos que la tecnología no solo debe resolver problemas reales, sino también crear oportunidades para aprender, experimentar, documentar y compartir conocimiento.</p>
  <p>POIDE Deck forma parte de nuestros esfuerzos de investigación y experimentación de código abierto, explorando el reciclaje de hardware, la ingeniería de software y la automatización programable.</p>
  <p><strong>Construir tecnología y compartir conocimiento.</strong></p>
  <sub>Diseñado y desarrollado en Colombia.</sub>
</div>
