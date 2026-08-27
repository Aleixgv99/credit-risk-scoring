# Calendario editorial

Plan de producción de **"Cómo presta un banco"**. 24 piezas en 21 semanas, cadencia semanal
fija.

Esto no es una lista de deseos: es un plan de producción con colchón, semanas marcadas de
esfuerzo doble y válvulas de escape. Las series de 23 entregas no mueren por falta de ideas,
mueren por una semana mala sin plan B.

---

## La estructura

| Semana | Qué se publica | Por qué así |
|---|---|---|
| **0** | **Post ancla**: la tesis y el arco completo | Establece de qué va todo antes de que llegue el primer dato. Es el roadmap convertido en prosa |
| **1-3** | Parte I completa — 2 posts por semana | Ráfaga de lanzamiento: quien llegue en la semana 4 encuentra archivo, no un newsletter vacío |
| **4-20** | Posts 6-22 — uno por semana | 17 semanas seguidas de contenido nuevo |

### Semanas 1-3, en detalle

| Semana | Martes | Viernes |
|---|---|---|
| 1 | 00 · Framing y carga de datos | 01 · Baseline: logística y AUC |
| 2 | 02 · Calibración, KS y matriz de costes | 03 · LightGBM y XGBoost |
| 3 | 04 · Explicabilidad con SHAP | 05 · Memo de crédito con un LLM local |

Los seis ya están escritos como notebooks. El trabajo de estas tres semanas es **convertirlos
en prosa**, no investigarlos — por eso caben dos por semana.

### Semanas 4-20

| Semana | Post | Semana | Post |
|---|---|---|---|
| 4 | 06 · ¿Por qué presta dinero un banco? | 13 | 15 · Basilea IRB ⚠️ |
| 5 | 07 · Lending Club: 2,3 M de solicitudes | 14 | 16 · RAROC: de la PD al precio |
| 6 | 08 · WOE, IV y binning monótono | 15 | 17 · Beneficio, no AUC |
| 7 | 09 · La scorecard de puntos | 16 | 18 · Reason codes y ECOA |
| 8 | 10 · Reject inference | 17 | 19 · Equidad y Reglamento de IA |
| 9 | 11 · Curvas de cosecha y la añada de 2007 | 18 | 20 · ¿Han matado los TFM a la scorecard? ⚠️ |
| 10 | 12 · Supervivencia en tiempo discreto ⚠️ | 19 | 21 · El motor de decisión ⚠️ |
| 11 | 13 · Riesgos competitivos | 20 | 22 · La carpeta del regulador |
| 12 | 14 · IFRS 9 ⚠️ | | |

⚠️ = **semana de esfuerzo doble**. Empezar con dos semanas de antelación.

---

## La regla que hace viable el semanal fijo

> **Nunca estás escribiendo el post que se publica esta semana.**

Objetivo: **3 posts de colchón**. Es la diferencia entre publicar semanalmente durante seis
meses y publicar semanalmente durante seis semanas.

Las tres semanas de ráfaga de la Parte I existen precisamente para construirlo: durante ellas
**no escribes Parte I** (ya está escrita, solo la conviertes en prosa), escribes las Partes II
y III. Si llegas a la semana 4 con los posts 6, 7 y 8 terminados, el plan funciona. Si llegas
con cero, el plan se cae en la semana 6.

Si el colchón baja de 2, se activa una válvula de escape esa semana en vez de forzar.

---

## Válvulas de escape

Piezas cortas, genuinamente útiles, escribibles en dos horas. Se sueltan cuando una semana se
tuerce, sin romper la racha ni publicar relleno. No son contenido de segunda: son referencia
que la gente guarda.

1. **"Las columnas de Lending Club que arruinan tu modelo sin que te enteres"**
   Ya investigado y escrito en [`notes/01-trampas-lending-club.md`](../notes/01-trampas-lending-club.md).
   Prácticamente solo hay que convertirlo en post. **Es la válvula más lista para usar.**
2. **"Glosario de riesgo de crédito para gente que viene de ML"**
   PD, LGD, EAD, scorecard, vintage, roll rate, through-the-cycle vs point-in-time.
3. **"Por qué la regresión logística le ganó a XGBoost"**
   Profundizar en el resultado de la Parte I con el paper de Grinsztajn como marco.
4. **"Cómo montar un sustituto sintético de un dataset que no puedes compartir"**
   Sale gratis del trabajo de Freddie Mac.
5. **"Qué le pregunté a la documentación de Basilea y qué entendí"**
   Post de aprendizaje honesto. Encaja con el encuadre del proyecto.

---

## La doctrina: qué hace que no sea uno más

Hay mil tutoriales de "predice el impago con XGBoost". Cinco reglas, aplicadas post a post,
son lo que separa esta serie de ese montón.

### 1. Cada post entrega un notebook que se ejecuta

No fragmentos de código. Un notebook que corre de principio a fin sobre un clon limpio del
repo, verificado en CI. Es raro, es verificable, y es la razón de que exista toda la
ingeniería del proyecto.

### 2. "El resultado incómodo" como sección recurrente

Una sección con nombre propio en cada post: dónde el experimento salió en contra de lo
esperado. Ya tienes el primero (la logística ganando al boosting) y probablemente tendrás el
segundo en el post 10 (el reject inference que no mejora nada).

Es la firma editorial de la serie. Nadie más lo hace porque da miedo, y es exactamente por eso
que funciona: es la parte que la gente lee y comparte.

### 3. Trabajo empírico original en al menos tres posts

La diferencia entre divulgar y aportar:

- **Post 20** — modelos fundacionales tabulares (TabICL v2, TabPFN-2.5) contra una scorecard
  bien construida, **medidos por beneficio en vez de por AUC**. Ese benchmark no está
  publicado por nadie, ni en inglés.
- **Post 10** — replicar *The Illusion of Improvement* (Scarone & Baeza-Yates, junio 2026)
  sobre Lending Club. Paper de dos meses, replicación con datos distintos.
- **Post 17** — traducir "+0,01 de AUC" a euros sobre la cartera real de Lending Club.

### 4. Fuentes primarias, no teléfono escacharrado

Citar BCBS 128 y el Reglamento (UE) 2024/1689, no el resumen de un blog que resumió otro blog.
Todo localizado en [`docs/bibliografia.md`](bibliografia.md).

Es lo que te permite escribir sobre Basilea sin ser economista: no estás dando tu opinión,
estás leyendo el documento y explicando lo que dice.

### 5. Cada título es una pregunta que alguien se hace de verdad

"¿Por qué presta dinero un banco?" en vez de "Introducción al riesgo de crédito".
"¿Han matado los modelos fundacionales a la scorecard?" en vez de "Modelos tabulares avanzados".

El título es la promesa. Una etiqueta de categoría no promete nada.

---

## Rutina semanal

Un ritmo repetible, ~6-8 horas por post normal:

| Cuándo | Qué |
|---|---|
| **Sábado** | Investigación y notebook del post N+3. Es el trabajo de verdad |
| **Domingo** | Entrada de devlog en bruto. Sin pulir — es materia prima |
| **Lunes** | Revisar que CI (cron) esté en verde |
| **Martes** | Publicar el post N. Anuncio corto en LinkedIn |
| **Miércoles** | Convertir el devlog del post N+1 en prosa |
| **Jueves** | Editar y pulir el post N+1. Dejarlo listo |

Tras publicar cada post, dos cosas de mantenimiento (5 minutos):

1. Actualizar la fila en [`roadmap.html`](roadmap.html): pill `wip` → `done` y enlazar el
   artículo. Republicar **a la misma URL** — ver [`docs/README.md`](README.md).
2. Actualizar la columna "Post" de la tabla del README.

---

## Señales de alarma

Cosas que indican que hay que ajustar el plan antes de que se rompa solo:

- **El colchón baja de 2 posts** → soltar una válvula de escape esa semana.
- **Dos semanas seguidas escribiendo el post que se publica** → el ritmo semanal no es
  sostenible con esta profundidad; pasar a quincenal es una decisión legítima, no un fracaso.
- **Un post ⚠️ sin empezar a una semana vista** → adelantar un post ligero e intercambiar.
- **Ganas de maquillar un resultado** → ese es exactamente el post que hay que escribir tal
  cual. Ver la regla 2.
