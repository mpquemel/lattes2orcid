# Lattes2Orcid — Manual de usuario

**Versión 1.0.0** · Autor: **Melhym Quemel** — <mpquemel@gmail.com> · [Página del proyecto](https://github.com/mpquemel/lattes2orcid)

## 1. Descripción

**Lattes2Orcid** (`lattes2orcid`) convierte el XML de un **Currículo Lattes** (CNPq, Brasil) en tres archivos que facilitan la importación de los datos del investigador a **ORCID**:

1. **BibTeX (`.bib`) con las publicaciones** — para importar en ORCID **Works** (Works → Add → Add BibTeX). En este archivo solo se incluyen las producciones bibliográficas.
2. **XML ORCID 3.0** con la formación académica y la trayectoria profesional — para usar con la API de ORCID o como referencia estructurada.
3. **Guía HTML accesible** — con los datos de Education y Employment listos para rellenar manualmente en ORCID, en una estructura de encabezados que NVDA lee con **H**, **K** y las teclas de flecha.

El objetivo principal es separar las **publicaciones** de las **afiliaciones**, evitando el problema habitual de que las entradas de Lattes aparezcan como "otros trabajos" en ORCID.

## 2. Requisitos

- **NVDA 2026.1 o posterior** (Python 3.13, 64 bits).
- **Windows 10 o posterior**.
- La **exportación XML de tu Currículo Lattes** (descargada de la plataforma Lattes del CNPq).
- Permiso de escritura en la carpeta donde se encuentra el XML (los tres archivos se crean junto a él).
- **No se requiere conexión a internet.**

## 3. Instalación

1. Descarga el paquete `lattes2orcid-1.0.0.nvda-addon`.
2. Abre el archivo directamente o ve a **Menú NVDA → Herramientas → Tienda de complementos → Instalar desde una fuente externa** y selecciona el archivo descargado.
3. Confirma el aviso de instalación y reinicia NVDA cuando se solicite.
4. Pulsa **NVDA+Shift+Alt+L** para empezar.

Para eliminarlo más adelante: **Menú NVDA → Herramientas → Tienda de complementos → Complementos instalados → Lattes2Orcid → Eliminar**.

## 4. Comandos y atajos de teclado

| Atajo | Categoría | Acción |
|---|---|---|
| **NVDA+Shift+Alt+L** | Lattes2Orcid | Abre el selector de archivos para elegir el XML de Lattes. |

> **Nota.** En versiones anteriores el atajo era **NVDA+L**, que en la distribución de teclado *Laptop* de NVDA es el comando nativo para leer la línea actual. El atajo se cambió a **NVDA+Shift+Alt+L** para evitar este conflicto. Puedes definir cualquier otro gesto en **Menú NVDA → Preferencias → Gestos de entrada → Lattes2Orcid**.

## 5. Uso paso a paso

1. Exporta el XML de tu Currículo Lattes desde la plataforma Lattes del CNPq y guárdalo en tu equipo (por ejemplo `4629884576807167.xml`).
2. Pulsa **NVDA+Shift+Alt+L**. Se abrirá el diálogo de selección de archivo.
3. Elige el archivo XML y pulsa **Enter**.
4. El complemento anuncia `Convirtiendo Lattes a ORCID...` y trabaja en segundo plano.
5. Al terminar, se crean tres archivos **en la misma carpeta que el XML**:

| Archivo | Contenido |
|---|---|
| `<nombre>_publicacoes.bib` | BibTeX con las publicaciones (importar en ORCID Works) |
| `<nombre>_orcid_afiliacoes.xml` | XML ORCID 3.0 con Education y Employment |
| `<nombre>_guia_orcid.html` | Guía HTML accesible para rellenar manualmente |

6. NVDA anuncia `Completado: N publicaciones, M afiliaciones.` y muestra un informe con el número de entradas y la ruta de cada archivo, preguntando si deseas abrir la carpeta. Elige **Sí** para abrirla en el Explorador de Windows.

### 5.1 Ejemplo con un currículo real

Con el XML `4629884576807167.xml` (7 publicaciones, 6 entradas de formación y 8 entradas de empleo), el complemento crea:

- `4629884576807167_publicacoes.bib` — 7 entradas BibTeX (`@article`, `@inproceedings`, `@incollection`, `@mastersthesis`...);
- `4629884576807167_orcid_afiliacoes.xml` — 6 entradas de formación y 8 entradas de empleo;
- `4629884576807167_guia_orcid.html` — la guía con los mismos datos.

> **Consejo.** El archivo `.bib` menciona su propio nombre en la guía HTML (por ejemplo `4629884576807167_publicacoes.bib`), por lo que no hay duda sobre qué archivo seleccionar en ORCID.

### 5.2 Qué se convierte a BibTeX

| Producción Lattes | Tipo BibTeX |
|---|---|
| Artículo en revista | `@article` |
| Ponencia en evento (actas) | `@inproceedings` |
| Capítulo de libro | `@incollection` |
| Libro | `@book` |
| Texto en periódico/revista | `@article` |
| Tesis / disertación | `@phdthesis` / `@mastersthesis` |

Cada entrada incluye título, año, autores (convertidos a `Apellido, Nombre`), revista/booktitle, volumen, número (fascículo o serie), páginas, ISSN, DOI, URL y nota (ISBN, fecha o naturaleza, cuando estén presentes).

> **Nota.** Solo se convierten las producciones bibliográficas. Las producciones técnicas (software, patentes, productos) no están incluidas en esta versión.

### 5.3 Qué se incluye en el XML ORCID y en la guía HTML

- **Education:** grado, especialización, máster, doctorado, posdoctorado, máster profesional — con institución, curso, año de inicio y de finalización (vacío si está en curso).
- **Employment:** institución y cargo (los campos de Lattes `OUTRO-ENQUADRAMENTO-FUNCIONAL-INFORMADO`, `ENQUADRAMENTO-FUNCIONAL`, `OUTRO-VINCULO-INFORMADO`, `TIPO-DE-VINCULO` se utilizan en este orden; los valores centinela de Lattes como `LIVRE` se ignoran).

> **Nota.** La **interfaz web** de ORCID no admite la importación de XML para Education y Employment. Usa la **guía HTML** para rellenarlos manualmente — la guía lista cada entrada con Organization, Department, Degree/Role, Start y End, listos para copiar y pegar. El XML sirve para la API de ORCID y como referencia estructurada.

## 6. Configuración

No existe panel de opciones: el complemento no tiene ajustes para configurar. El atajo se puede cambiar en **Menú NVDA → Preferencias → Gestos de entrada → Lattes2Orcid**.

## 7. Privacidad

El complemento funciona sin conexión: solo lee el XML que seleccionaste y guarda los tres archivos junto a él. No se conecta a internet ni envía datos a ningún sitio.

## 8. Solución de problemas

- **"Selecciona el archivo XML de Lattes"** — el diálogo se abrió vacío; asegúrate de que el archivo XML esté guardado en el disco.
- **"No se encontraron entradas en el XML."** — el archivo no es un XML del Currículo Lattes o no contiene producciones bibliográficas ni afiliaciones; confirma la exportación en la plataforma Lattes.
- **"Error de conversión. Consulta el registro."** — el XML está dañado o la carpeta no tiene permiso de escritura; consulta los detalles en el registro de NVDA (**Menú NVDA → Herramientas → Ver el registro**).
- **"No se puede escribir en disco en este modo."** — NVDA está en modo seguro o no puede escribir con la configuración actual; hazlo en una sesión normal.
- **El atajo no responde** — comprueba el gesto en **Gestos de entrada** y verifica que el complemento esté habilitado.
- **En ORCID las entradas aparecen como "otros trabajos"** — ese es precisamente el motivo de este complemento: importa el `.bib` solo en **Works** y rellena Education/Employment manualmente con la guía HTML.

## 9. Historial de versiones

### 1.0.0

- Versión inicial.
- Convierte el XML de Lattes en BibTeX (publicaciones), XML ORCID 3.0 (education/employment) y una guía HTML accesible.
- Tratamiento de ISSN y DOI, filtrado de valores centinela de Lattes y soporte para posdoctorado y máster profesional.
- Interfaz y manual traducidos a 17 idiomas.

## 10. Licencia

GPL v2 — misma licencia que NVDA.

## 11. Créditos

- Autor: Melhym Quemel — <mpquemel@gmail.com>
