# Portal turístico de Casablanca

Proyecto Integrado desarrollado por estudiantes de Ingeniería
en Informática de INACAP Valparaíso, en colaboración con la
Municipalidad de Casablanca.

## Descripción

Plataforma web destinada a promover los atractivos turísticos,
el patrimonio cultural y natural, la historia y las experiencias
turísticas de la comuna de Casablanca.

El sistema incorpora un portal público y un panel de gestión
municipal que permite administrar, revisar y publicar contenidos
turísticos mediante un flujo editorial controlado.

## Equipo de desarrollo

- Javier Ignacio Sepúlveda Flores.
- Thomas Olivares Cardenas.
- Mauricio Garrido Contreras.

## Funcionalidades

### Portal público

- Catálogo dinámico de atractivos turísticos.
- Noticias y novedades publicadas por el equipo municipal.
- Información turística de Casablanca y Quintay.
- Mapa interactivo de 15 lugares de Quintay y directorio de servicios turísticos.
- Información histórica y patrimonial.
- Información sobre gastronomía, viñas y turismo.
- Pronóstico meteorológico de tres días mediante WeatherAPI.
- Diseño adaptable a dispositivos móviles.
- Interfaz disponible en español, inglés, portugués y francés.

### Panel de gestión municipal

- Autenticación de usuarios.
- Administración de usuarios y roles.
- Gestión de atractivos turísticos.
- Redacción de noticias, publicación por administradores y retiro de publicaciones.
- Administración de imágenes y contenidos.
- Versionamiento editorial.
- Envío de contenidos a revisión.
- Solicitud de correcciones.
- Aprobación y publicación de contenidos.
- Retiro de publicaciones.
- Registro de eventos de auditoría.
- Siete movimientos recientes por atractivo y consulta paginada de la auditoría completa.
- Detalle de campos modificados en las ediciones realizadas desde esta versión.

## Tecnologías utilizadas

| Componente | Tecnología |
|---|---|
| Backend | Python 3.11 / Django 5.2 |
| API REST | Django REST Framework |
| Frontend | HTML5, CSS3 y JavaScript |
| Base de datos | SQLite |
| Meteorología | WeatherAPI.com |
| Control de versiones | Git y GitHub |
| Pruebas | Django Test Framework / unittest |

## Arquitectura

El sistema utiliza una arquitectura web centralizada basada
en Django, responsable de la lógica de negocio, la gestión
de datos, la autenticación y la publicación de contenidos.

El frontend consume los datos del catálogo, las noticias publicadas
y el servicio meteorológico mediante las funcionalidades del backend.

El servicio meteorológico consulta WeatherAPI desde el servidor,
protegiendo las credenciales y aplicando una caché de 15 minutos.

## Estructura del proyecto

```text
Proyecto-Integrador-MuniCasaBlanca/
├── src/
│   ├── apps/
│   │   ├── accounts/
│   │   ├── audit/
│   │   ├── catalog/
│   │   ├── mediafiles/
│   │   └── weather/
│   ├── config/
│   ├── static/
│   ├── templates/
│   ├── .env.example
│   ├── .gitignore
│   ├── manage.py
│   └── requirements.txt
└── README.md
```

## Requisitos previos

- Python 3.11.
- Git.
- Conexión a Internet para consultar WeatherAPI.
- Una API Key gratuita de WeatherAPI.com para el servicio
  meteorológico.

## Instalación en Windows

### 1. Clonar el repositorio

```powershell
git clone https://github.com/SAFAjsf/Proyecto-Integrador-MuniCasaBlanca.git
cd Proyecto-Integrador-MuniCasaBlanca
cd src
```

### 2. Crear el entorno virtual

```powershell
python -m venv .venv
```

### 3. Activar el entorno virtual

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Instalar dependencias

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Configurar variables de entorno

Crear el archivo de configuración local:

```powershell
Copy-Item .env.example .env
```

Generar una clave secreta para Django:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Editar el archivo `.env` e incorporar la clave generada
y la API Key de WeatherAPI.

```env
DJANGO_SECRET_KEY=clave_generada
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
WEATHERAPI_KEY=clave_weatherapi
```

La API Key puede obtenerse gratuitamente en:

https://www.weatherapi.com/

Las credenciales no deben publicarse en el repositorio.

### 6. Aplicar migraciones

```powershell
python manage.py migrate
```

### 7. Configurar roles y permisos

```powershell
python manage.py configurar_roles
```

### 8. Crear un superusuario

```powershell
python manage.py createsuperuser
```

### 9. Cargar el catálogo turístico inicial

Validar los recursos necesarios:

```powershell
python manage.py cargar_catalogo_demo --simular
```

Cargar los contenidos:

```powershell
python manage.py cargar_catalogo_demo
```

Este comando importa ocho atractivos turísticos con fotografías,
descripciones, secciones, recomendaciones, versiones iniciales
y registros de auditoría.

El comando evita duplicados y conserva los atractivos existentes.

Los contenidos importados corresponden a datos iniciales de
demostración y deben ser validados institucionalmente antes
de su utilización oficial.

### 10. Cargar las noticias publicadas incluidas en el proyecto

```powershell
python manage.py loaddata noticias_publicadas
```

Se importan tres noticias con su estado publicado y la versión visible
en el portal. Ejecútalo solo en una instalación nueva, después de `migrate`.
Si la instalación ya tiene noticias, este archivo podría reemplazar registros
con los mismos identificadores.

### 11. Ejecutar el servidor

```powershell
python manage.py runserver
```

Acceder a:

http://127.0.0.1:8000/

## Rutas principales

| Ruta | Descripción |
|---|---|
| `/` | Portal turístico |
| `/atractivos/` | Catálogo turístico |
| `/clima/` | Información meteorológica |
| `/historia/` | Historia de Casablanca |
| `/vinas/` | Valle y viñas |
| `/quintay/` | Información de Quintay |
| `/quintay/mapa/` | Mapa turístico interactivo de Quintay |
| `/servicios-turisticos/` | Directorio turístico inicial |
| `/noticias/` | Noticias |
| `/como-llegar/` | Información de acceso |
| `/ruta-vino/` | Información sobre la ruta del vino |
| `/cuentas/login/` | Acceso municipal |
| `/gestion/` | Panel de gestión |
| `/gestion/noticias/` | Redacción y publicación de noticias |
| `/gestion/atractivos/<id>/auditoria/` | Historial editorial completo de una ficha |
| `/admin/` | Administración de Django |

El panel muestra los siete movimientos más recientes de cada atractivo;
el enlace «Auditoría completa» permite consultar todos los registros,
incluidos los de sus borradores. Las acciones anteriores a esta actualización
conservan la descripción que tenían. Las ediciones nuevas registran también
los valores anteriores y posteriores de campos, imágenes, secciones y
recomendaciones. Se deshabilitaron en el panel los borrados de borradores y
fichas para preservar la relación entre versiones y eventos.

El mapa utiliza datos locales del material turístico municipal y el directorio
parte del folleto QR entregado al proyecto. Confirmar contenidos y datos de
contacto antes de su publicación institucional.

## API REST

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/api/v1/categorias/` | Listado de categorías |
| GET | `/api/v1/atractivos/` | Listado de atractivos publicados |
| GET | `/api/v1/atractivos/<slug>/` | Detalle de atractivo |
| GET | `/api/v1/noticias/` | Noticias publicadas, ordenadas por fecha |
| GET | `/api/clima/?ubicacion=casablanca` | Clima de Casablanca |
| GET | `/api/clima/?ubicacion=quintay` | Clima de Quintay |

## Roles del sistema

### Visitante

Puede consultar la información turística publicada sin
necesidad de autenticarse.

### Editor de contenido

Puede crear y modificar borradores de contenido turístico,
y enviar versiones a revisión.

### Administrador

Puede revisar versiones, solicitar correcciones, aprobar
contenidos y retirar publicaciones.

### Superusuario

Posee permisos administrativos completos, incluyendo
la gestión de usuarios.

## Flujo editorial

```mermaid
flowchart TD
    A[Borrador] --> B[Pendiente de revisión]
    B --> C{Revisión}
    C -->|Solicitar correcciones| D[Observada]
    D --> A
    C -->|Aprobar| E[Publicada]
    E --> F[Nueva versión en borrador]
    F --> B
```

Las modificaciones realizadas sobre un atractivo publicado
no se muestran públicamente hasta que su nueva versión
sea aprobada.

El sistema conserva las versiones históricas y registra
los eventos relevantes mediante auditoría editorial.

### Noticias

Desde `/gestion/noticias/`, un editor redacta el titular, resumen,
contenido, categoría, enlace de origen e imagen opcional. Queda como
borrador hasta que un administrador pulse «Publicar». Las ediciones posteriores
no alteran el texto visible hasta una nueva publicación; «Retirar»
lo quita del sitio. La portada y `/noticias/` muestran únicamente
las publicaciones activas. En una instalación nueva, las tres noticias
publicadas del proyecto se cargan desde `src/` con:

```powershell
python manage.py loaddata noticias_publicadas
```

No ejecutes `cargar_noticias_iniciales` después: su contenido ya está incluido.
La Fiesta Navideña y la visita a Kingston son convocatorias de diciembre
de 2026: revísalas y retíralas cuando terminen. El encuentro de turismo
está redactado como noticia pasada.
La imagen navideña incluida se recreó a partir de la captura de la
publicación del 20 de diciembre; si dispones del afiche oficial original,
puedes reemplazarla desde el panel y volver a publicar la noticia.

### Noticias en otra instalación

Cada instalación usa su propia base SQLite (`src/db.sqlite3`), que Git
excluye. Clonar el repositorio transfiere el archivo de noticias, pero no
lo carga automáticamente: ejecuta `python manage.py migrate` y después
`python manage.py loaddata noticias_publicadas` desde `src/`. Las tres
noticias quedarán visibles en `/noticias/`. Si la base ya contiene noticias,
no cargues el archivo sin revisar antes posibles identificadores repetidos.

Para trasladar **exactamente tus noticias actuales**, incluidas las ediciones
y el estado publicado o retirado, exporta únicamente ambos modelos desde
`src/` de la instalación de origen:

```powershell
$exportacion = Join-Path $env:USERPROFILE "Downloads\casablanca-noticias.json"
python -X utf8 manage.py dumpdata catalog.Noticia catalog.NoticiaPublicada --indent 2 --output $exportacion
```

Copia ese archivo a la nueva instalación. En el destino, desde `src/`,
aplica las migraciones y carga el archivo en lugar de la carga incluida
en el proyecto:

```powershell
python manage.py migrate
python manage.py configurar_roles
$exportacion = Join-Path $env:USERPROFILE "Downloads\casablanca-noticias.json"
python manage.py loaddata $exportacion
```

Usa este procedimiento en una base que aún no tenga noticias. Repetir
`loaddata` puede reemplazar ediciones hechas después de la exportación.
Si subiste imágenes para noticias, copia también `src/media/noticias/` al
mismo directorio de la instalación de destino: el JSON guarda rutas,
pero no los archivos de imagen. La carga incluida en el proyecto trae
sus imágenes iniciales; la exportación de nuevas noticias no las incorpora.
Las cuentas municipales se crean por separado; no forman parte de esta
exportación.

## Servicio meteorológico

El sistema obtiene información meteorológica mediante
el plan gratuito de WeatherAPI.com.

Características:

- Consulta de Casablanca y Quintay.
- Pronóstico de tres días.
- Caché de 15 minutos.
- Protección de credenciales.
- Validación de localidades.
- Manejo de errores del proveedor.
- Respuestas JSON normalizadas.

El frontend consulta exclusivamente el endpoint
meteorológico de Django.

Atribución: [WeatherAPI.com](https://www.weatherapi.com/).

## Pruebas automatizadas

Desde el directorio `src/`:

```powershell
python manage.py check
python manage.py test -v 2
```

La batería cubre el flujo editorial, la auditoría, los permisos,
las noticias, las páginas públicas y la integración meteorológica.

Las pruebas meteorológicas utilizan respuestas simuladas,
por lo que no consumen la cuota de WeatherAPI.

## Seguridad

- Credenciales almacenadas en variables de entorno.
- Contraseñas gestionadas mediante Django.
- Protección CSRF.
- Control de acceso mediante roles y permisos.
- Sesiones con expiración por inactividad.
- Separación entre contenidos públicos y borradores.
- Control de acceso a archivos multimedia.
- Registro de eventos de auditoría.
- Exclusión de credenciales y datos locales mediante Git.

## Consideraciones de despliegue

La configuración incluida está orientada al desarrollo
y la demostración académica.

Para un despliegue productivo se requiere configurar:

- HTTPS.
- Servidor WSGI o ASGI de producción.
- Base de datos de producción.
- Almacenamiento persistente de archivos multimedia.
- Caché compartida cuando existan múltiples procesos.
- Variables de entorno y dominios autorizados.
- Copias de seguridad y monitoreo.
- DJANGO_DEBUG=False.

## Contexto académico

Proyecto desarrollado en el marco de la asignatura Proyecto
Integrado de INACAP Valparaíso, en colaboración con la
Municipalidad de Casablanca.
