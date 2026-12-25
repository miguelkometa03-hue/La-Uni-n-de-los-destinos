# La Unión de los destinos

Serie de ciencia ficción de **200 capítulos**, creada como animatics en HTML (viñetas, cámara animada, diálogos, música y voces).

**Personajes principales:** Miguel Ángel (14 años) y Shimaitín, una cefalópoda alienígena que también tiene cuerpo humano.

## Estructura del repositorio

```
opening/            Opening de la serie (HTML con imágenes)
biblia/             Biblia de personajes y mundo (consistencia de la serie)
capitulos/cap-NN/   Un capítulo por carpeta: cap-NN.html + guion-planes.json + escenas.md
musica/             Música de fondo
herramientas/       Scripts auxiliares (voces)
```

- `cap-NN.html`: animatic completo con imágenes y música incluidas. Se abre en el navegador, sin instalar nada.
- `escenas.md`: descripción de escenas plano por plano (quién habla, viñeta, cámara, duración y texto).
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
| 07 | El carbón mágico y los vecinos del humo | ✅ | ⏳ | pendiente |
| 08 | Cenizas y fantasmas | ✅ | ⏳ | pendiente |
| 09 | El Arquitecto de Bambú y la Doma de la Bestia | ✅ | ⏳ | pendiente |
| 10 | La Química del Pegante y las Paredes de Estiércol | ✅ | ⏳ | pendiente |
| 11 | La Tiranía de la Herramienta | ✅ | ⏳ | pendiente |
| 12 | El Faro de Calor y la Borradora Cósmica | ✅ | ⏳ | pendiente |
| 13 | El Laboratorio del Volcán y el Vidrio Verde | ✅ | ⏳ | pendiente |
| 14 | Los Profetas Silenciosos del Vidrio | ✅ | ⏳ | pendiente |
| 15 | El Ojo de Vidrio y la Peste Roja | ✅ | ⏳ | pendiente |
| 16 | El Puente, la Aspirina y el Gran Sharmu | ✅ | ⏳ | pendiente |
| 17 | El Juez de la Piedra y el Test de los Oficios | ✅ | ⏳ | pendiente |
| 18 | El Ala Delta de Bambú | ✅ | ⏳ | pendiente |
| 19 | El Relámpago en la Botella | ✅ | ⏳ | pendiente |
| 20 | El Leviatán de Cuatro Corazones y el Mamut que Odiaba la Física | ✅ | ⏳ | pendiente |
| 21 | La Farmacopea de Piedra y la Química de los Sueños | ✅ | ⏳ | pendiente |
| 22 | La Piedra Líquida y el Acero Vegetal | ✅ | ⏳ | pendiente |
| 23 | El Cementerio Negro y la Torre de los Vapores | ✅ | ⏳ | pendiente |
| 24 | El Muro que Detuvo al Río y la Rebelión de la Panza Llena | ✅ | ⏳ | pendiente |
| 25 | El Templo de Cloro y la Ducha de la Inmortalidad | ✅ | ⏳ | pendiente |
| 26 | La Pizarra de los Huesos y el Pienso luego como | ✅ | ⏳ | pendiente |
| 27 | La Deserción Masiva y el Hilo Blanco de la Vida | ✅ | ⏳ | pendiente |
| 28 | La Sinfonía de las Válvulas y el Rugido del Alcohol | ✅ | ⏳ | pendiente |
| 29 | El Silencio de la Huelga y la Voz del Cielo | ✅ | ⏳ | pendiente |
| 30 | La Carta Magna de la Selva y las Olimpiadas de Acero | ✅ | ⏳ | pendiente |
| 31 | El Plástico Eterno y los Atletas del Barro | ✅ | ⏳ | pendiente |
| 32 | El Parlamento del Miedo y el Leviatán de Hierro | ✅ | ⏳ | pendiente |
| 33 | El Martillo Sónico y los Pulmones de Cobre | ✅ | ⏳ | pendiente |
| 34 | El Espejo de Plata y los Mapas de la Tierra Roja | ✅ | ⏳ | pendiente |
| 35 | La Alquimia de la Vanidad | ✅ | ⏳ | pendiente |
| 36 | El Mapa de la Tierra Muerta y la Paradoja del Ancho de Banda | ✅ | ⏳ | pendiente |
| 37 | Las Islas Muertas y la Biolixiviación | ✅ | ⏳ | pendiente |
| 38 | La Sangre Plateada y el Molino de Bolas | ✅ | ⏳ | pendiente |
| 39 | La Atlántida de Hormigón y la Mentira del Senado | ✅ | ⏳ | pendiente |
| 40 | La Lección de la Luz y el Hilo que no se Funde | ✅ | ⏳ | pendiente |
| 41 | El Radar y la Muerte del Krakem | ✅ | ⏳ | pendiente |
| 42 | La Alquimia del Concreto y el Domo del Abismo | ✅ | ⏳ | pendiente |
| 43 | La Criogenia y el Terror del Flúor | ✅ | ⏳ | pendiente |
| 44 | La Batisfera y el Ascensor del Abismo | ✅ | ⏳ | pendiente |
| 45 | El Cable Roto y el Sacrificio de Dientes-Chuecos | ✅ | ⏳ | pendiente |
| 46 | La Escala Industrial y la Fundición Submarina | ✅ | ⏳ | pendiente |
| 47 | La Nevera, Caballo de Troya del Cohete | ✅ | ⏳ | pendiente |
| 48 | La Junta Maldita y el Codex Drako | ✅ | ⏳ | pendiente |
| 49 | El Bloqueo de Borak y la Confesión de Miguel | ✅ | ⏳ | pendiente |
| 50 | El Ojo de Cíclope y el Corcho de Vapor | ✅ | ⏳ | pendiente |
| 51 | El Lanzamiento Frío y la Órbita | ✅ | ⏳ | pendiente |
| 52 | La Antena sobre la Colina | ✅ | ⏳ | pendiente |
| 53 | La Prometeo y el Regreso al Cuerpo | ✅ | ⏳ | pendiente |
| 54 | La Lección del Frasco Roto y Kepler-452b | ✅ | ⏳ | pendiente |
| 55 | El Hombre de Plomo y las Piedras que Arden | ✅ | ⏳ | pendiente |
| 56 | La Pólvora, el Acero Inoxidable y el Tratado de Korus | ✅ | ⏳ | pendiente |
| 57 | El Microscopio, el Jabón y la Pila de Volta | ✅ | ⏳ | pendiente |
| 58 | El Muro de Hierro y el Puente Sabotado | ✅ | ⏳ | pendiente |
| 59 | El Duelo de las Esferas | ✅ | ⏳ | pendiente |
| 60 | La Gorda Berta y Los Diez | ✅ | ⏳ | pendiente |
| 61 | El Tónico Envenenado | ✅ | ⏳ | pendiente |
| 62 | El Espectroscopio y la Redención ante el Gremio | ✅ | ⏳ | pendiente |
| 63 | La Nevera de Amoníaco y la Sangre de Cobalto | ✅ | ⏳ | pendiente |
| 64 | La Logia del Prisma y el Rey Manchado | ✅ | ⏳ | pendiente |
| 65 | El Maná del Pálido y el Primer Senado | ✅ | ⏳ | pendiente |
| 66 | La República Tecnocrática y el Paciente Cero | ✅ | ⏳ | pendiente |
| 67 | La Batidora del Diablo y el Cojinete de Aire | ✅ | ⏳ | pendiente |
| 68 | El Metro y la Micropipeta | ✅ | ⏳ | pendiente |
| 69 | El Petróleo y el Detector de Wolframita | ✅ | ⏳ | pendiente |
| 70 | La Triple Hélice y el Imperio de la Salud | ✅ | ⏳ | pendiente |
| 71 | El Tejedor de Datos y el Monstruo del Limosno | ✅ | ⏳ | pendiente |
| 72 | Insulina sin Monstruos y el Paciente Cero | ✅ | ⏳ | pendiente |
| 73 | El Delta de los Hijos del Lodo y la PCR | ✅ | ⏳ | pendiente |
| 74 | El Sudor Rojo y el Cañón de Cobalto | ✅ | ⏳ | pendiente |
| 75 | Zarek y la Guerra Química | ✅ | ⏳ | pendiente |
| 76 | El Viento Verde y la Orina de la Salvación | ✅ | ⏳ | pendiente |
| 77 | El Globo de Hidrógeno y el Ojo Infrarrojo | ✅ | ⏳ | pendiente |
| 78 | El Ojo del Fantasma y el Globo Negro | ✅ | ⏳ | pendiente |
| 79 | La Captura de Zarek | ✅ | ⏳ | pendiente |
| 80 | El Ojo de Sauron y la Escritura de la Vida | ✅ | ⏳ | pendiente |
| 81 | La Rana del Sabotaje y el Punto Verde | ✅ | ⏳ | pendiente |
| 82 | La Ley de Patentes y los Teléfonos Espía | ✅ | ⏳ | pendiente |
| 83 | El Telegráfono y la Nova Atlántida | ✅ | ⏳ | pendiente |
| 84 | La Piedra que Grita | ✅ | ⏳ | pendiente |
| 85 | El Tigre Químico y la Nube de Vapor | ✅ | ⏳ | pendiente |
| 86 | La Suspensión Magnética y el Espejo de Molibdeno | ✅ | ⏳ | pendiente |
| 87 | El Fuego Invisible | ✅ | ⏳ | pendiente |
| 88 | El Cartógrafo de la Mente | ✅ | ⏳ | pendiente |
| 89 | El Telar de Carne | ✅ | ⏳ | pendiente |
| 90 | El Fin del Decimal | ✅ | ⏳ | pendiente |
| 91 | Las Compuertas | ✅ | ⏳ | pendiente |
| 92 | El Acarreo y la Regla de Calculo | ✅ | ⏳ | pendiente |
| 93 | Donde Duerme un Numero | ✅ | ⏳ | pendiente |
| 94 | La Cinta Infinita | ✅ | ⏳ | pendiente |
| 95 | El Programa Almacenado | ✅ | ⏳ | pendiente |
| 96 | El Primer Algoritmo | ✅ | ⏳ | pendiente |
| 97 | La Maquina que Esperara a Miguel | ✅ | ⏳ | pendiente |
| 98 | El Oraculo de los SQUID y el Muro de Fuego | ✅ | ⏳ | pendiente |
| 99 | Despertar sin un Pedazo | ✅ | ⏳ | pendiente |
| 100 | Milian | ✅ | ⏳ | pendiente |
| 101 | El Programa que Parece Pensar | ✅ | ⏳ | pendiente |
| 102 | La Pequeña Gobernadora | ✅ | ⏳ | pendiente |
| 103 | Hierro con Mostrador | ✅ | ⏳ | pendiente |
| 104 | Lían y la Pregunta | ✅ | ⏳ | pendiente |
| 105 | Lo que se Perdió | ✅ | ⏳ | pendiente |
| 106 | Medio Camino | ✅ | ⏳ | pendiente |
| 107 | Ensayo de Despedida | ✅ | ⏳ | pendiente |
| 108 | El Último Día del Plazo | ✅ | ⏳ | pendiente |
| 109 | La Huella Desaparece | ✅ | ⏳ | pendiente |
| 110 | Cuarenta y Cinco Años | ✅ | ⏳ | pendiente |
| 111 | Treinta Años por Delante | ✅ | ⏳ | pendiente |
| 112 | La Luz que no se Decide | ✅ | ⏳ | pendiente |
| 113 | Lo que Lían Merecía | ✅ | ⏳ | pendiente |
| 114 | Paquetes de Energía | ✅ | ⏳ | pendiente |
| 115 | El Gato en la Caja | ✅ | ⏳ | pendiente |
| 116 | Dos que no se Separan | ✅ | ⏳ | pendiente |
| 117 | El Qubit | ✅ | ⏳ | pendiente |
| 118 | El Enemigo es el Ruido | ✅ | ⏳ | pendiente |
| 119 | Puertas con Luz | ✅ | ⏳ | pendiente |
| 120 | El Cristal que Respondió | ✅ | ⏳ | pendiente |
| 121 | La Fiebre Gris | ✅ | ⏳ | pendiente |
| 122 | El Número que Crece | ✅ | ⏳ | pendiente |
| 123 | Los que se Van | ✅ | ⏳ | pendiente |
| 124 | La Sangre de Lían | ✅ | ⏳ | pendiente |
| 125 | La Sala de Espera | ✅ | ⏳ | pendiente |
| 126 | Átomos que no Caben | ✅ | ⏳ | pendiente |
| 127 | Cuarentena en el Pantano | ✅ | ⏳ | pendiente |
| 128 | Ocho Qubits | ✅ | ⏳ | pendiente |
| 129 | El Último Barco | ✅ | ⏳ | pendiente |
| 130 | La Cura que Mata a Uno de Cada Veinte | ✅ | ⏳ | pendiente |
| 131 | Lo que Shimaitín Calló | ✅ | ⏳ | pendiente |
| 132 | El Peso de la Lentitud | ✅ | ⏳ | pendiente |
| 133 | Votar la Velocidad | ✅ | ⏳ | pendiente |
| 134 | La Inspección | ✅ | ⏳ | pendiente |
| 135 | Lo que no se Puede Copiar | ✅ | ⏳ | pendiente |
| 136 | Tres para Cuidar a Uno | ✅ | ⏳ | pendiente |
| 137 | El Diamante Sucio | ✅ | ⏳ | pendiente |
| 138 | La Sombra en el Cielo | ✅ | ⏳ | pendiente |
| 139 | Silencio de Radio | ✅ | ⏳ | pendiente |
| 140 | La Pregunta del Visitante | ✅ | ⏳ | pendiente |
| 141 | La Respuesta del Visitante | ✅ | ⏳ | pendiente |
| 142 | La Línea Roja | ✅ | ⏳ | pendiente |
| 143 | Qué es Útil | ✅ | ⏳ | pendiente |
| 144 | Aprender de Ejemplos | ✅ | ⏳ | pendiente |
| 145 | El Programa que Encontró un Fraude | ✅ | ⏳ | pendiente |
| 146 | La Sonda Baja | ✅ | ⏳ | pendiente |
| 147 | El Interruptor | ✅ | ⏳ | pendiente |
| 148 | Plan de Cenizas | ✅ | ⏳ | pendiente |
| 149 | Lo que Shimaitín Eligió | ✅ | ⏳ | pendiente |
| 150 | El Veredicto | ✅ | ⏳ | pendiente |
| 151 | Seis Meses | ✅ | ⏳ | pendiente |
| 152 | El Sello | ✅ | ⏳ | pendiente |
| 153 | La Oferta del Hierro | ✅ | ⏳ | pendiente |
| 154 | La Copia | ✅ | ⏳ | pendiente |
| 155 | El Viaje al Hierro | ✅ | ⏳ | pendiente |
| 156 | El Regente | ✅ | ⏳ | pendiente |
| 157 | El Ingeniero | ✅ | ⏳ | pendiente |
| 158 | El Registro Compartido | ✅ | ⏳ | pendiente |
| 159 | La Última Lección | ✅ | ⏳ | pendiente |
| 160 | El Primer Silencio | ✅ | ⏳ | pendiente |
| 161 | La Respuesta | ✅ | ⏳ | pendiente |
| 162 | El Consejo | ✅ | ⏳ | pendiente |
| 163 | Lo que se Deja | ✅ | ⏳ | pendiente |
| 164 | El Salto | ✅ | ⏳ | pendiente |
| 165 | La Franja del Crepúsculo | ✅ | ⏳ | pendiente |
| 166 | Cinco Patas | ✅ | ⏳ | pendiente |
| 167 | Isótopo | ✅ | ⏳ | pendiente |
| 168 | El Niño de las Grietas | ✅ | ⏳ | pendiente |
| 169 | Amplitud y Cero | ✅ | ⏳ | pendiente |
| 170 | La Señal en el Cielo | ✅ | ⏳ | pendiente |
| 171 | El Minero | ✅ | ⏳ | pendiente |
| 172 | La Regla de los Auditores | ✅ | ⏳ | pendiente |
| 173 | El Frasco | ✅ | ⏳ | pendiente |
| 174 | Dos Cuerpos | ✅ | ⏳ | pendiente |
| 175 | Miguel | ✅ | ⏳ | pendiente |
| 176 | Elena | ✅ | ⏳ | pendiente |
| 177 | Cartas de Kepler | ✅ | ⏳ | pendiente |
| 178 | El Minero Baja | ✅ | ⏳ | pendiente |
| 179 | La Despedida | ✅ | ⏳ | pendiente |
| 180 | Hasta Dónde | ✅ | ⏳ | pendiente |
| 181 | La Voz en el Cristal | ✅ | ⏳ | pendiente |
| 182 | La Escuela de la Franja | ✅ | ⏳ | pendiente |
| 183 | La Espiral y el Cálculo | ✅ | ⏳ | pendiente |
| 184 | El Cristal y el Ácido | ✅ | ⏳ | pendiente |
| 185 | El Trineo no es Gratis | ✅ | ⏳ | pendiente |
| 186 | El Precio de «Compensada» | ✅ | ⏳ | pendiente |
| 187 | La Biblioteca de los Muertos | ✅ | ⏳ | pendiente |
| 188 | El Examen | ✅ | ⏳ | pendiente |
| 189 | El Idioma del Minero | ✅ | ⏳ | pendiente |
| 190 | La Respuesta de la Escuela | ✅ | ⏳ | pendiente |
| 191 | La Respuesta del Minero | ✅ | ⏳ | pendiente |
| 192 | Funciones Objetivo | ✅ | ⏳ | pendiente |
| 193 | El Puerto de Mantenimiento | ✅ | ⏳ | pendiente |
| 194 | La Memoria Marcada «Leer» | ✅ | ⏳ | pendiente |
| 195 | La Línea Roja de Penumbra | ✅ | ⏳ | pendiente |
| 196 | El Interruptor | ✅ | ⏳ | pendiente |
| 197 | La Pregunta Final | ✅ | ⏳ | pendiente |
| 198 | Apagado con Nombre | ✅ | ⏳ | pendiente |
| 199 | Lo que Guardan los que no Olvidan | ✅ | ⏳ | pendiente |
| 200 | La Unión de los Destinos | ✅ | ⏳ | pendiente |
| 201 | El Ojo de Cronos | ✅ | ⏳ | pendiente |
| 202 | Lo que la Luz no Guarda | ✅ | ⏳ | pendiente |
| 203 | Las Cuatro Preguntas | ✅ | ⏳ | pendiente |
| 204 | La Sala 104 | ✅ | ⏳ | pendiente |
| 205 | La Madre y el que se Quedó | ✅ | ⏳ | pendiente |
| 206 | Orión | ✅ | ⏳ | pendiente |
| 207 | Félix | ✅ | ⏳ | pendiente |
| 208 | La Factura | ✅ | ⏳ | pendiente |
| 209 | El Cadáver que Gira | ✅ | ⏳ | pendiente |
| 210 | La Cuchara | ✅ | ⏳ | pendiente |
| 211 | El Observador | ✅ | ⏳ | pendiente |
| 212 | Quién Sube a la Cápsula | ✅ | ⏳ | pendiente |
| 213 | El Salto | ✅ | ⏳ | pendiente |
| 214 | Zipaquirá, 2014 | ✅ | ⏳ | pendiente |
| 215 | Lo que no se Cambia | ✅ | ⏳ | pendiente |
| 216 | La Cuenta Final | ✅ | ⏳ | pendiente |
| 217 | El Veredicto de los Auditores | ✅ | ⏳ | pendiente |
| 218 | Lisset | ✅ | ⏳ | pendiente |
| 219 | El Camino a Zipaquirá | ✅ | ⏳ | pendiente |
| 220 | La Unión de los Destinos | ✅ | ⏳ | pendiente |

✅ listo · ⏳ pendiente.

**Videos MP4:** todavía no están subidos a Releases (pendiente). Cuando se suban, cada capítulo tendrá su release con el MP4.

Los capítulos 7 y 8 tienen todavía viñetas provisionales y voces robóticas del navegador: falta incrustar sus imágenes y voces.

La **biblia de personajes** está en [`biblia/biblia-de-personajes.md`](biblia/biblia-de-personajes.md).

## Cómo se hace un capítulo

1. Guion en HTML (plano por plano) con sus imágenes.
2. Voces grabadas por los personajes, con el número de plano antes de cada línea.
3. Render a MP4 con cámara animada, música y voces sincronizadas.

## Notas

- Las voces de los capítulos 1, 2 y 6 son grabaciones propias del autor.
- Proyecto personal. Todos los derechos reservados al autor, salvo que se indique otra licencia.
