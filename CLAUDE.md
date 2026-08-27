# CLAUDE.md

Contexto del proyecto para cualquier sesión de Claude Code abierta en este directorio.

## Qué es esto

**"Cómo presta un banco"** — un curso abierto en español sobre riesgo de crédito, publicado
en Substack, construido en público. 23 entregas, de "¿por qué presta dinero un banco?" hasta
capital regulatorio, equidad, regulación vigente y estado del arte.

**La tesis que vertebra todo:**

> Un modelo de crédito no es un clasificador. Es un input a una decisión de **precio** y de
> **capital** bajo restricción regulatoria.

De ahí se deriva por qué el AUC es la métrica equivocada, por qué el corte nunca es 0,5, y
por qué la industria sigue firmando scorecards de puntos.

Lo escribe Aleix, ML/analytics engineer (recsys, optimización de marketing), **no economista**.
El encuadre es aprendizaje honesto en público, no autoridad.

## Estado

- **Parte I (notebooks 00-05): escrita.** El pipeline ingenuo — EDA, logística, calibración
  y costes, boosting, SHAP, memo con LLM local.
- **Partes II-VII (posts 6-22): pendientes.** Ver `docs/roadmap.html` y `docs/calendario.md`.
- Ingeniería en pie: paquete `creditrisk`, tests, CI en verde.
- **Pendiente inmediato:** fontanería de datos (registry, `creditrisk fetch`,
  `creditrisk doctor`, `llm/client.py` con degradación elegante).

## Comandos

```bash
make sync        # entorno + paquete editable
make test        # tests rápidos
make test-all    # tests + notebooks 00-04 de punta a punta
make lint        # ruff
make notebooks   # reejecuta los 6 notebooks en orden, regenera models/
make help        # todos los targets
```

## Invariantes — si alguna cambia, algo se ha roto

Estas cifras están publicadas. `tests/test_published_numbers.py` las protege.

| Cifra | Valor | Dónde |
|---|---|---|
| AUC de la baseline (test) | **0,803** | notebook 01 |
| KS | **0,522** | notebook 02 |
| Coste con umbral 0,5 → óptimo | **193 → 123** en umbral **0,25** | notebook 02 |
| Ranking de modelos | **la logística gana** a LightGBM y XGBoost en las tres métricas | notebook 03 |

Ese último es el resultado incómodo del proyecto y se publicó tal cual. No se maquilla.

## Convenciones

**Idioma:** todo en español — código comentado, notebooks, commits, documentación.

**Los notebooks son la narrativa; `src/` es el vocabulario.** Una función pasa al paquete
solo cuando (a) un segundo notebook la necesita, o (b) es una fórmula con respuesta
verificable, o sea testeable. Si no, se queda **a la vista en el notebook**, que es donde el
lector la lee. Ejemplo: `CODE_MAPS` sigue inline en el notebook 00 porque ese post *enseña*
la decodificación; esconderla mataría el post.

El paquete crece **detrás** de la escritura, nunca por delante. Nada de andamiar módulos
vacíos para posts que aún no existen.

**Resultados incómodos se reportan tal cual.** Es el mejor activo del proyecto. Si un
experimento sale en contra de lo esperado, va al post así, con la hipótesis de por qué.

## Lo que NO se hace

- **No reformatear notebooks.** Son prosa publicada; ruff los excluye a propósito. Un import
  "sin usar" suele ser deliberado.
- **No tocar un notebook ya publicado** sin añadir una celda `## Errata`. La gente los cita.
- **No commitear `models/`.** Pickles regenerables con `make notebooks`; se rompen al cambiar
  de versión de scikit-learn.
- **No commitear datasets grandes.** Lending Club y Freddie Mac no son redistribuibles. Solo
  German Credit (80 KB, CC BY 4.0) y subsets de enseñanza en `data/samples/`.
- **No inventar cifras regulatorias.** Basilea e IFRS 9 se citan de fuente primaria
  (`docs/bibliografia.md`), nunca de memoria ni de un blog.

## Dónde está cada cosa

| Ruta | Qué es |
|---|---|
| `notebooks/` | El curso. La narrativa. |
| `src/creditrisk/` | Lo reutilizable y lo verificable. |
| `tests/` | Sobre todo fórmulas con valor de referencia y las cifras publicadas. |
| `docs/ingenieria.md` | Por qué existe cada pieza de ingeniería, explicado desde cero. |
| `docs/bibliografia.md` | Libros, papers y fuentes primarias, por parte del curso. |
| `docs/calendario.md` | Plan editorial: 21 semanas, colchón, válvulas de escape. |
| `docs/roadmap.html` | Mapa visual del curso → artifact publicado (ver `docs/README.md`). |
| `notes/` | Apuntes de referencia destilados. Conceptos, no diario. |
| `devlog.md` | Diario de sesión. Material en bruto para los posts. Más reciente arriba. |

## Enlaces

- Repo: https://github.com/Aleixgv99/credit-risk-scoring
- Mapa del curso: https://claude.ai/code/artifact/46bf395a-fead-4651-a4bc-04e0ad1ceec7
  (para actualizarlo hay que republicar **a esa misma URL** — ver `docs/README.md`)
