# La Unión de los destinos

Serie de ciencia ficción de **200 capítulos**, creada como animatics en HTML (viñetas, cámara animada, diálogos, música y voces).

**Personajes principales:** Miguel Ángel (14 años) y Shimaitín, una cefalópoda alienígena que también tiene cuerpo humano.

## Estructura del repositorio

```
opening/            Opening de la serie (HTML con imágenes)
capitulos/cap-NN/   Un capítulo por carpeta: cap-NN.html + guion-planes.json
musica/             Música de fondo
herramientas/       Scripts auxiliares (voces)
```

- `cap-NN.html`: animatic completo con imágenes y música incluidas. Se abre en el navegador, sin instalar nada.
- `guion-planes.json`: guion del capítulo plano por plano (quién habla, viñeta, diálogo, cámara y duración).
- Los videos MP4 son pesados (50 a 135 MB cada uno) y GitHub bloquea archivos de más de 100 MB, por eso no van dentro del código. Se guardan aparte, en **Releases** (cada archivo puede pesar hasta 2 GB).

## Estado de los capítulos

| N.º | Título | HTML | Voces reales | Video MP4 |
|----|--------|:----:|:------------:|:---------:|
| Opening | ¿Quién escribió la primera ley? | ✅ | — | pendiente |
| 01 | La muerte, un fallo biológico | ✅ | ✅ | pendiente |
| 02 | El precio de la cura | ✅ | ✅ | pendiente |
| 03 | Última vez: la muerte es a propósito | ✅ | ⏳ | pendiente |
| 04 | El miedo y la motivación | ✅ | ⏳ | pendiente |
| 05 | El fogón de Basalto y la química del miedo | ✅ | ⏳ | pendiente |
| 06 | El mapa de ácidos y la sutura viva | ✅ | ✅ | pendiente |
| 07 a 200 | Por escribir | | | |

✅ listo · ⏳ pendiente.

**Videos MP4:** todavía no están subidos a Releases (pendiente). Cuando se suban, cada capítulo tendrá su release con el MP4.

## Cómo se hace un capítulo

1. Guion en HTML (plano por plano) con sus imágenes.
2. Voces grabadas por los personajes, con el número de plano antes de cada línea.
3. Render a MP4 con cámara animada, música y voces sincronizadas.

## Notas

- Las voces de los capítulos 1, 2 y 6 son grabaciones propias del autor.
- Proyecto personal. Todos los derechos reservados al autor, salvo que se indique otra licencia.
