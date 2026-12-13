# 🕷️ Haking--WEB — Web Downloader / Crawler

Herramienta en **Python** para rastrear un sitio web y descargar sus recursos públicos (HTML, imágenes, scripts, documentos, etc.). También muestra información básica del servidor y comprueba si existen rutas comunes. Está pensada para **fines educativos y de auditoría autorizada**.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Estado](https://img.shields.io/badge/estado-educativo-orange)

---

## 📋 Tabla de contenidos

- [Características](#-características)
- [Requisitos](#-requisitos)
- [Instalación](#-instalación)
- [Uso](#-uso)
- [Ejemplo de salida](#-ejemplo-de-salida)
  - [Captura de ejecución](#-captura-de-ejecución)
- [Cómo funciona](#-cómo-funciona)
- [Configuración](#-configuración)
- [Estructura del proyecto](#-estructura-del-proyecto)
- [Aviso legal y uso ético](#-aviso-legal-y-uso-ético)
- [Mejoras futuras](#-mejoras-futuras)
- [Contribuir](#-contribuir)
- [Licencia](#-licencia)

---

## ✨ Características

- 🌐 **Información del servidor**: resuelve la IP del host y muestra los encabezados HTTP de respuesta.
- 🔗 **Rastreo recursivo** de enlaces internos del mismo dominio, con profundidad máxima configurable (por defecto `2`).
- 📥 **Descarga de recursos** según una lista de extensiones válidas (web, imágenes, documentos, audio, video y archivos comprimidos).
- 📁 **Organización automática**: crea una carpeta con el nombre del dominio para guardar todo lo descargado.
- 🔎 **Búsqueda de rutas comunes** (`robots.txt`, `sitemap.xml`, `admin/`, `backup/`, etc.) para detectar cuáles responden con código `200`.

## 🧰 Requisitos

- Python 3.8 o superior
- Librerías:
  - [`requests`](https://pypi.org/project/requests/)
  - [`beautifulsoup4`](https://pypi.org/project/beautifulsoup4/)

## ⚙️ Instalación

```bash
# 1. Clona el repositorio
git clone https://github.com/Aldair-Desarrollador-de-Software/Haking--WEB.git
cd Haking--WEB

# 2. (Opcional) Crea un entorno virtual
python -m venv venv
source venv/bin/activate      # En Windows: venv\Scripts\activate

# 3. Instala las dependencias
pip install requests
pip install beautifulsoup4
```

## 🚀 Uso

Ejecuta el script y, cuando lo pida, ingresa la URL inicial (incluyendo `http://` o `https://`):

```bash
python crawler.py
```

```text
Ingrese la URL inicial: https://ejemplo.com
```

Los archivos descargados se guardarán en una carpeta con el nombre del dominio (por ejemplo, `ejemplo.com/`).

## 🖥️ Ejemplo de salida

```text
=== Información del Servidor ===
Host: ejemplo.com
IP: 93.184.216.34
Encabezados del servidor:
  Content-Type: text/html; charset=UTF-8
  Server: ...
===============================

[+] HTML guardado: ejemplo.com/index.html
[+] Guardado: ejemplo.com/style.css
[+] Guardado: ejemplo.com/logo.png

[+] Iniciando búsqueda en rutas comunes...
[!] Encontrado: https://ejemplo.com/robots.txt

[✓] Extracción finalizada.
```

### 📸 Captura de ejecución

Ejemplo real del crawler en funcionamiento en Windows (`cmd.exe`), descargando los recursos (CSS, JS, imágenes y PDF) de un sitio y mostrando cada archivo con el prefijo `[+] Guardado:`:

![Ejecución del crawler en la terminal](<img width="1366" height="768" alt="image" src="https://github.com/user-attachments/assets/cad4c2b3-b521-462f-bf4c-06bb035a2307" />
)

## 🔍 Cómo funciona

| Función | Descripción |
|---|---|
| `server_info(url)` | Obtiene la IP del host y los encabezados HTTP mediante una petición `HEAD`. |
| `create_folder(url)` | Crea la carpeta de destino a partir del dominio. |
| `download_file(url, folder)` | Descarga un recurso y lo guarda en disco por bloques. |
| `crawl(url, visited, folder, depth, max_depth)` | Rastrea la página, guarda el HTML, analiza las etiquetas `a`, `img`, `script`, `link` y `source`, y sigue los enlaces internos. |
| `brute_force_paths(base_url, folder)` | Prueba una lista de rutas comunes (`COMMON_PATHS`) y reporta las que responden con `200`. |

**Flujo general:**

1. Se muestra la información del servidor.
2. Se crea la carpeta de destino.
3. Se rastrea el sitio y se descargan los recursos con extensiones válidas.
4. Se comprueban las rutas comunes.

## 🛠️ Configuración

Puedes ajustar el comportamiento editando estas variables en `crawler.py`:

| Variable | Descripción | Valor por defecto |
|---|---|---|
| `VALID_EXTS` | Extensiones de archivo que se descargarán. | Web, imágenes, documentos, audio, video y comprimidos |
| `COMMON_PATHS` | Rutas que se probarán en el sitio objetivo. | `index.php`, `login.php`, `admin/`, `robots.txt`, `sitemap.xml`, … |
| `max_depth` (en `crawl`) | Profundidad máxima del rastreo. | `2` |

## 📂 Estructura del proyecto

```text
Haking--WEB/
├── crawler.py    # Script principal
├── images/
│   └── captura.png   # Captura de ejecución usada en el README
└── README.md     # Documentación
```

## ⚖️ Aviso legal y uso ético

> **Usa esta herramienta únicamente en sitios que te pertenezcan o sobre los que tengas autorización expresa y por escrito.**

- Rastrear o sondear sitios sin permiso puede violar los términos de servicio del sitio y la legislación vigente en tu país.
- Respeta el archivo `robots.txt` y evita sobrecargar los servidores (considera añadir pausas entre peticiones).
- El autor no se hace responsable del mal uso de este software. Es una herramienta con fines **educativos** y de **auditoría autorizada**.

## 🗺️ Mejoras futuras

- [ ] Argumentos por línea de comandos (`argparse`) para URL, profundidad y carpeta de salida.
- [ ] Respetar automáticamente las reglas de `robots.txt`.
- [ ] Pausa configurable entre peticiones (*rate limiting*).
- [ ] Conservar la estructura de directorios del sitio (evitar sobrescribir archivos con el mismo nombre).
- [ ] Manejo de excepciones más específico y registro en un archivo de log.
- [ ] Soporte para `User-Agent` personalizado y cabeceras.
- [ ] Opción de exportar un reporte (JSON/CSV) con los recursos encontrados.

## 🤝 Contribuir

¡Las contribuciones son bienvenidas!

1. Haz un fork del proyecto.
2. Crea una rama: `git checkout -b feature/nueva-funcionalidad`
3. Haz commit de tus cambios: `git commit -m "Agrega nueva funcionalidad"`
4. Sube la rama: `git push origin feature/nueva-funcionalidad`
5. Abre un Pull Request.

## 📄 Licencia

Este proyecto aún no tiene una licencia definida. Se recomienda añadir una (por ejemplo, [MIT](https://choosealicense.com/licenses/mit/)) en un archivo `LICENSE`.

## 👤 Autor

**Aldair — Desarrollador de Software**
GitHub: [@Aldair-Desarrollador-de-Software](https://github.com/Aldair-Desarrollador-de-Software)
