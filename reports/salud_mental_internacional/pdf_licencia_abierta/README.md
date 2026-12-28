# Copias locales de documentos OMS con licencia abierta

Esta carpeta contiene copias locales de publicaciones de la Organización Mundial de la Salud cuya licencia **CC BY-NC-SA 3.0 IGO** se verificó en la ficha editorial o en el aviso de derechos del propio PDF.

## Alcance

El script `../descargar_pdfs_oms_abiertos.py` descarga únicamente cuatro publicaciones con licencia comprobada:

- *Mental Health Atlas 2011* (2011).
- *Mental Health Atlas 2020* (publicado en 2021).
- *Mental Health Atlas 2024* (publicado en 2025).
- *World mental health today: latest data* (2025).

No se incluyen aquí documentos de los que solo se haya comprobado que existe una descarga. La disponibilidad en línea no basta para presumir permiso de redistribución.

## Condiciones de uso

Las cuatro obras se identifican con la licencia **Creative Commons Attribution-NonCommercial-ShareAlike 3.0 IGO (CC BY-NC-SA 3.0 IGO)**. Se comparten para fines no comerciales, con atribución correcta y bajo la misma licencia o una equivalente. No se utiliza el logotipo de la OMS ni se sugiere respaldo institucional.

La licencia de la obra no necesariamente cubre elementos acreditados a terceros dentro del documento. Quien reutilice tablas, fotografías, figuras u otros materiales identificados como de terceros debe comprobar sus condiciones por separado.

## Integridad

Después de ejecutar el script de descarga se genera `manifest_sha256.csv`, con tamaño y huella SHA-256 de cada PDF efectivamente descargado. La huella permite comprobar que una copia no cambió; no sustituye la comprobación de derechos.

## Fuentes de licencia

- OMS, política general de derechos y licencias: https://www.who.int/about/policies/publishing/copyright
- *Mental Health Atlas 2011*: https://www.who.int/publications/i/item/9799241564359
- *Mental Health Atlas 2020*: https://www.who.int/publications/i/item/9789240036703
- *Mental Health Atlas 2024*: https://www.who.int/publications/i/item/9789240114487
- *World mental health today: latest data*: https://www.who.int/publications/i/item/9789240113817

## Nota de conservación

Las copias se descargan desde los repositorios oficiales de la OMS. Se conservan sus avisos de licencia y datos bibliográficos. La publicación de una copia en este repositorio no implica que el laboratorio sea editor ni titular de los documentos.
