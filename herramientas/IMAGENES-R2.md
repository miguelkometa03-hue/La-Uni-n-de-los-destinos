# Imágenes, audio y música en Cloudflare R2

Bucket público: [https://pub-8dca442dbf164ea6a220c1652b259c21.r2.dev](https://pub-8dca442dbf164ea6a220c1652b259c21.r2.dev)

Cada capítulo busca su imagen en R2 y, si no existe, deja el dibujo actual:

1. `imagenes/cap-NNN/plano-PPP.webp`  (una imagen por plano, PPP = número de plano con 3 cifras, p. ej. plano-007)
2. `imagenes/cap-NNN/<viñeta>.webp`   (una imagen por viñeta/escena; nombres en `capitulos/cap-NNN/prompts.md`)

Subida: poner los archivos en Drive (`LaUnion/subir/imagenes/cap-NNN/...`) y correr el cuaderno `Subir_a_R2_La_Union.ipynb`.
Audio: `audio/cap-NNN/...`, música: `musica/...`.
