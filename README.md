# Credit Risk Scoring — aprendiendo riesgo de crédito en público

> **"Entrené un modelo de crédito con 0.803 de AUC. Un banco no lo habría aprobado.
> Este es el porqué."**

Un curso en español sobre riesgo de crédito, construido en público y de cero: desde
*¿por qué presta dinero un banco?* hasta scorecards, capital regulatorio, IFRS 9,
fairness, regulación vigente y estado del arte.

La tesis que lo vertebra todo:

> Un modelo de crédito **no es un clasificador**. Es un input a una decisión de
> **precio** y de **capital** bajo restricción regulatoria. Todo lo demás se deriva
> de ahí — incluido por qué el AUC es la métrica equivocada y por qué la industria
> sigue usando scorecards de puntos en 2026.

Contexto: soy ML/analytics engineer (recsys, optimización de marketing), no economista.
Esto es exploración honesta y documentada, no una clase magistral desde la autoridad.

## ⚠️ Aviso

Material **educativo**. No es asesoramiento financiero. Los modelos de este repositorio
no están validados para tomar decisiones reales de crédito y no deben usarse para ello.
Los resultados salen de datasets públicos con limitaciones que se documentan en cada
notebook.

## Progreso

**Parte I — El pipeline ingenuo** (todo lo que un curso de ML te dice que hagas)

| # | Tema | Estado | Post |
|---|---|---|---|
| 0 | Framing + carga de datos | ✅ | |
| 1 | Baseline (regresión logística, AUC) | ✅ | |
| 2 | Evaluación seria (calibración, KS, matriz de costes) | ✅ | |
| 3 | Mejores modelos (LightGBM/XGBoost) | ✅ | |
| 4 | Explicabilidad (SHAP) | ✅ | |
| 5 | LLM → credit memo en lenguaje natural | ✅ | |

Resultado honesto de la Parte I: **la regresión logística ganó al gradient boosting**
en las tres métricas. Y eso resultó ser lo de menos — el problema real era que estaba
midiendo lo que no importa.

**Partes II-VII** — la economía del préstamo, el oficio clásico (WOE, scorecards,
reject inference), el tiempo (supervivencia, riesgos competitivos), el dinero
(IFRS 9, Basel, RAROC, beneficio), las personas (reason codes, fairness, EU AI Act)
y el motor de decisión. En construcción.

## Empezar

Necesitas [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/Aleixgv99/credit-risk-scoring.git
cd credit-risk-scoring

make sync          # entorno + paquete creditrisk en modo editable
uv run jupyter lab
```

Los datos de la Parte I (German Credit, 1000 filas) van **incluidos en el repo**: no hay
que descargar nada ni registrarse en ningún sitio.

**Ejecuta los notebooks en orden (00 → 05).** Cada uno guarda en `models/` artefactos que
el siguiente carga. `models/` no se versiona a propósito: los pickles se rompen al cambiar
de versión de scikit-learn. Para regenerarlos todos de golpe: `make notebooks`.

Dependencias de sistema (solo notebooks 03 y 05):

```bash
brew install libomp                       # LightGBM en macOS
brew install ollama                       # notebook 05 (LLM local)
ollama pull qwen2.5:7b-instruct           # 4.7 GB
```

Si no las instalas, los notebooks 00-02 y 04 funcionan igual.

Otros comandos: `make test`, `make lint`, `make help`.

## Documentación

- **[docs/roadmap.html](docs/roadmap.html)** — el mapa visual del curso: las 7 partes, las 23
  entregas y qué desbloquea cada dataset.
- **[docs/ingenieria.md](docs/ingenieria.md)** — por qué existe cada pieza de ingeniería,
  explicado desde cero: los tests, el Makefile, CI, `uv`, la estructura del paquete, y qué se
  descartó y por qué.
- **[docs/bibliografia.md](docs/bibliografia.md)** — libros, papers y fuentes primarias,
  organizados por parte del curso.
- **[docs/calendario.md](docs/calendario.md)** — plan editorial: 21 semanas, regla del
  colchón, válvulas de escape y la doctrina de diferenciación.
- **[notes/](notes/)** — apuntes de referencia. Empezando por las
  [trampas del dataset de Lending Club](notes/01-trampas-lending-club.md), que conviene leer
  antes de tocarlo.

## Estructura

- `notebooks/` — el curso, notebook a notebook. **La narrativa.**
- `src/creditrisk/` — el vocabulario: lo que un notebook reutiliza de otro, o lo que
  tiene una respuesta correcta y por tanto se puede testear.
- `tests/` — sobre todo fórmulas con valor de referencia publicado, y las cifras que
  aparecen en los posts (`test_published_numbers.py`).
- `data/raw/` — German Credit original (UCI)
- `notes/` — apuntes de referencia destilados (conceptos, no diario)
- `devlog.md` — diario de sesión a sesión, material en bruto para los posts

Los módulos entran en `src/` **detrás** de la escritura, nunca por delante: una función
se mueve al paquete cuando un segundo notebook la necesita, o cuando es una fórmula
verificable. Si no, se queda a la vista en el notebook, que es donde el lector la lee.

## Dataset

**German Credit Data** (Hofmann, Universität Hamburg, vía UCI) — 1000 solicitantes,
clasificación binaria buen/mal pagador. Elegido *como juguete*: pequeño y ya limpio,
para atravesar el pipeline completo sin fricción de datos. Sus limitaciones son parte
de la lección.

Las partes siguientes usan datos reales: Lending Club (2,3M solicitudes aceptadas y
27M rechazadas, con tipos de interés e importes reales) y Freddie Mac (hipotecas con
performance mensual desde 1999, incluida la crisis financiera).

## Dónde se cuenta esto

- Build log crudo → este repo (`devlog.md`)
- Writeup por episodio → Substack
- Anuncio corto → LinkedIn

## Licencia

Código MIT, prosa CC BY 4.0. Ver [LICENSE](LICENSE).
