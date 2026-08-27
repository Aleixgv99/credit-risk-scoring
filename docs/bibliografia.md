# Bibliografía

Organizada por parte del curso, no alfabéticamente: lo que importa es *qué leer antes de
escribir qué post*.

**Regla del proyecto:** las afirmaciones regulatorias se citan de **fuente primaria**. Nunca
de memoria, nunca del resumen de un blog. Basilea e IFRS 9 son terreno donde equivocarse en
público sale caro, y el proyecto no tiene la autoridad de un economista para permitírselo.

---

## Libros de referencia

Los cuatro que cubren el oficio. No hace falta leerlos enteros: sirven como referencia por
capítulos según el post.

| Libro | Para qué | Notas |
|---|---|---|
| **Baesens, Roesch & Scheule — _Credit Risk Analytics_** (Wiley, 2016) | La referencia general del curso. PD, LGD, EAD, validación, low default portfolios, stress testing, Basilea | Los ejemplos son en SAS, pero existe *The R Companion* gratuito. La teoría es independiente del lenguaje |
| **Siddiqi — _Intelligent Credit Scoring_** (Wiley, 2ª ed. 2017) | **El libro del scorecard.** Binning, WOE, escalado a puntos, gobierno del modelo | El más práctico para los posts 8-9. Escrito por alguien que ha construido scorecards de verdad |
| **Thomas, Edelman & Crook — _Credit Scoring and Its Applications_** (SIAM, 2ª ed.) | El fundamento académico. Reject inference, medidas de rendimiento, aceptación | Thomas y Crook son también autores de los papers seminales de reject inference |
| **Bolder — _Credit-Risk Modelling_** (Springer, 2018) | Fundamentos teóricos **con recetas numéricas en Python** | El más matemático. Útil para las partes IV-V (supervivencia, capital) |

---

## Fuentes primarias regulatorias

Estas son las que se citan en los posts. Todas gratuitas.

### Capital (Parte V, post 15)

- **BCBS — _An Explanatory Note on the Basel II IRB Risk Weight Functions_** (julio 2005)
  → https://www.bis.org/bcbs/irbriskweight.htm
  El documento del que sale la fórmula IRB: modelo de Vasicek de un solo factor, invarianza
  de cartera, distinción pérdida esperada / inesperada, calibración al percentil 99,9 %.
  **De aquí salen también los valores de referencia de `tests/test_basel.py`.**

- **BCBS — marco de Basilea consolidado** → https://www.bis.org/basel_framework/
  Para las correlaciones de activos prescritas por clase de exposición (hipotecas 0,15;
  QRRE 0,04; otras retail con la forma exponencial).

### Contabilidad (Parte V, post 14)

- **IFRS 9 _Financial Instruments_**, sección de deterioro → https://www.ifrs.org/
  El modelo de tres etapas (12 meses vs pérdida esperada a vida), criterios de incremento
  significativo del riesgo, y la exigencia de escenarios macro prospectivos ponderados.

### Regulación de IA y crédito (Parte VI, posts 18-19)

- **Reglamento (UE) 2024/1689 (Reglamento de IA)**, Anexo III → https://eur-lex.europa.eu/
  El crédito a personas físicas es **sistema de alto riesgo**, tanto si decide como si solo
  asiste a un humano. Obligaciones en los artículos 9-17 (proveedor) y 26 (implantador).

- **Reglamento (UE) 2026/1744 (_Digital Omnibus_)**, DOUE 24 julio 2026
  Retrasa la aplicación para sistemas autónomos del Anexo III del **2 de agosto de 2026** al
  **2 de diciembre de 2027**. Dato reciente: verificar si ha vuelto a moverse antes de
  publicar el post 19.

- **Equal Credit Opportunity Act / Regulation B** (EEUU, 12 CFR 1002)
  → https://www.consumerfinance.gov/rules-policy/regulations/1002/
  Obliga a dar razones concretas al denegar crédito (*adverse action notice*) y prohíbe usar
  atributos protegidos como justificación. Es el origen de los *reason codes* del post 18.

---

## Papers por tema

### Reject inference (Parte III, post 10)

- **Scarone & Baeza-Yates — _The Illusion of Improvement: Reject Inference Strategies in
  Credit Scoring_** (arXiv **2606.18479**, junio 2026, rev. agosto 2026)
  → https://arxiv.org/abs/2606.18479
  **El más importante para este post, y tiene dos meses.** Demuestra que el reject inference
  produce modelos cuya *accuracy sube mientras el recall se desploma*: una mejora ilusoria que
  esconde peor capacidad real de filtrar impagos. Proponen exploración controlada (aprobar
  deliberadamente un 2-5 % de rechazados) como alternativa. Evalúan dos métodos de ML sobre
  tres datasets reales.
  Replicar esto sobre Lending Club es contenido original, no divulgación.

- **Banasik, Crook & Thomas — _Sample selection bias in credit scoring models_**
  (Journal of the Operational Research Society, 2003). El planteamiento clásico del problema.

- **Banasik & Crook — _Reject inference, augmentation, and sample selection_**
  (European Journal of Operational Research, 2007). Compara los métodos clásicos:
  augmentación, parcelación, corrección de Heckman.

- **Ehrhardt, Biernacki, Vandewalle, Heinrich & Beben — _Reject inference methods in credit
  scoring_** (Journal of Applied Statistics, 2021). Revisión moderna. Ehrhardt tiene además
  material abierto en https://adimajo.github.io/

### Beneficio (Parte V, post 17)

- **Verbraken, Bravo, Weber & Baesens — _Development and application of consumer credit
  scoring models using profit-based classification measures_** (EJOR, 2014).
  La medida **EMP** (Expected Maximum Profit): alternativa al AUC que incorpora beneficios y
  pérdidas esperadas, y da el punto de corte óptimo.
  Implementaciones: paquete `EMP` en R (con ejemplos numéricos publicados que sirven de valor
  de referencia para los tests) y `EMP-Py` del Banking Analytics Lab
  → https://github.com/Banking-Analytics-Lab/EMP-Py

### Supervivencia e IFRS 9 (Parte IV, posts 12-13; Parte V, post 14)

- **_Approaches for modelling the term-structure of default risk under IFRS 9: A tutorial
  using discrete-time survival analysis_** (arXiv **2507.15441**)
  → https://arxiv.org/abs/2507.15441
  Tutorial directamente aplicable: estructura temporal de la PD con supervivencia en tiempo
  discreto, orientado a IFRS 9. Probablemente la lectura más rentable de la Parte IV.

- **Deng (1997)** — primer trabajo que aplica riesgos competitivos a impago y amortización
  anticipada en hipotecas. El origen de la idea del post 13.

### Equidad (Parte VI, post 19)

- **Kleinberg, Mullainathan & Raghavan — _Inherent Trade-Offs in the Fair Determination of
  Risk Scores_** (arXiv **1609.05807**, ITCS 2017)
  → https://arxiv.org/abs/1609.05807
  **El teorema de imposibilidad.** Cuando las tasas base difieren entre grupos, ningún
  algoritmo puede satisfacer simultáneamente calibración e igualdad de tasas de error. La
  equidad obliga a elegir qué métrica cumples, no a encontrar la que las cumple todas.

- **Chouldechova (2017)** — *Fair prediction with disparate impact*. El mismo resultado por
  otra vía, en el contexto de reincidencia.

- **_Fairness in Credit Scoring: Assessment, Implementation and Profit Implications_**
  (arXiv **2103.01907**) → https://arxiv.org/abs/2103.01907
  Une equidad y beneficio: cuánto cuesta en dinero imponer cada criterio de equidad. Es
  exactamente el ángulo del post 19 y evita que quede en un sermón abstracto.

### Modelos tabulares (Parte VII, post 20)

- **Grinsztajn, Oyallon & Varoquaux — _Why do tree-based models still outperform deep
  learning on tabular data?_** (arXiv **2207.08815**, NeurIPS 2022)
  → https://arxiv.org/abs/2207.08815
  45 datasets. Los árboles siguen siendo estado del arte en datos tabulares medianos (~10 k).
  Tres razones: robustez ante variables no informativas, preservación de la orientación de
  los datos, y capacidad de aprender funciones irregulares.
  **Contexto directo para el resultado de la Parte I**, donde la logística ganó al boosting.

- **Hollmann et al. — _Accurate predictions on small data with a tabular foundation model_**
  (*Nature*, enero 2025) → https://www.nature.com/articles/s41586-024-08328-6
  TabPFN v2: un transformer preentrenado con millones de datasets sintéticos, que en una sola
  pasada bate a gradient boosting en datasets de hasta ~10 k filas y 500 variables.

- **TabPFN-2.5** (arXiv 2511.08667) y **TabICL v2** (2026) — la evolución. TabICL v2 escala a
  ~500 k filas y es **open source completo**; los pesos de RealTabPFN tienen licencia **no
  comercial**, dato relevante si el benchmark se publica.

- Panorama actualizado: *The state of Tabular Foundation Models (2026)*
  → https://mindfulmodeler.substack.com/p/the-state-of-tabular-foundation-models

---

## Librerías

| Librería | Para qué | Cuándo |
|---|---|---|
| [`optbinning`](https://github.com/guillermo-navas-palencia/optbinning) | Binning óptimo con restricciones de monotonía, WOE, scorecards | Posts 8-9. ~17× más rápido que `scorecardpy` y con más restricciones. **Úsalo como oráculo en los tests**, no en el código del post |
| [`scorecardpy`](https://github.com/ShichenXie/scorecardpy) | Port en Python del `scorecard` de R | Alternativa a optbinning; útil para contrastar |
| [`lifelines`](https://lifelines.readthedocs.io/) | Supervivencia clásica (Kaplan-Meier, Cox) | Post 12, como oráculo |
| [`PyDTS`](https://arxiv.org/abs/2204.05731) | Supervivencia en **tiempo discreto con riesgos competitivos** | Post 13. Es justo el modelo que necesita el curso |
| [`fairlearn`](https://fairlearn.org/) | Métricas y mitigación de sesgo | Post 19, como oráculo |
| [`mapie`](https://mapie.readthedocs.io/) / `crepes` | Predicción conformal | Post 20 |
| `EMP-Py` | Medida EMP | Post 17 |

**Patrón del proyecto:** implementar la técnica en ~30 líneas dentro de `src/creditrisk/`
—eso es el post— y meter la librería establecida como dependencia **solo de desarrollo**,
usada como oráculo en los tests. Así las dependencias de ejecución se mantienen pequeñas, los
tests tienen verdad de referencia, y hay una respuesta creíble a "¿por qué reimplementas esto?".

---

## Datasets

| Dataset | Acceso | Qué desbloquea |
|---|---|---|
| **German Credit** (UCI) → https://archive.ics.uci.edu/dataset/144/ | Incluido en el repo, CC BY 4.0 | Parte I |
| **Lending Club** → Kaggle `wordsforthewise/lending-club` | Cuenta de Kaggle, ~1,8 GB | Partes II-III. ~2,26 M aceptadas × 151 cols + ~27 M rechazadas × 9 cols |
| **Freddie Mac Single-Family Loan-Level** → https://www.freddiemac.com/research/datasets | Registro gratuito | Partes IV-V. Usar los *sample files* oficiales (50 000 préstamos por cosecha), no los ficheros completos |

⚠️ **Antes de tocar Lending Club, leer [`notes/01-trampas-lending-club.md`](../notes/01-trampas-lending-club.md).**
Hay una docena de columnas que filtran el resultado y un problema de sesgo de supervivencia
que invalidan el modelo sin que salte ninguna alarma.

---

## Recursos abiertos

- **Adrien Ehrhardt** → https://adimajo.github.io/ — material sobre reject inference y
  scoring, incluida su tesis.
- **_An Overview on the Landscape of R Packages for Credit Scoring_** (arXiv 2006.11835) —
  panorámica útil aunque sea de R: los nombres de las técnicas son los mismos.
- **Banking Analytics Lab** → https://github.com/Banking-Analytics-Lab — el grupo de Cristian
  Bravo, coautor de la medida EMP.
