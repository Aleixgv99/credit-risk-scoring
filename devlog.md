# Devlog

Diario de sesión a sesión. Material en bruto para los posts semanales — se escribe
rápido y sin pulir, se edita después al convertirlo en post.

Plantilla a copiar en cada sesión:

```
## AAAA-MM-DD — [30 min / sesión larga]
- Qué me proponía:
- Qué hice / aprendí:
- Qué se rompió o me sorprendió:
- Siguiente paso concreto:
```

---

<!-- Nuevas entradas debajo de esta línea, la más reciente arriba -->

## 2026-08-27 (6) — sesión larga
- Qué me proponía: dejar de hacer notebooks sueltos y decidir en qué se convierte
  esto. La pregunta real: cómo pasar de "tutorial de ML con datos de crédito" a
  algo que enseñe riesgo de crédito de verdad, de cero a avanzado.
- Qué hice / aprendí: plan del curso completo (~23 posts, 7 partes) y los tres
  primeros pasos de ingeniería. La tesis que lo vertebra todo y que me faltaba:
  **un modelo de crédito no es un clasificador, es un input a una decisión de
  precio y de capital bajo restricción regulatoria**. De ahí se deriva por qué el
  AUC es la métrica equivocada, por qué el corte no es 0.5, y por qué la
  industria sigue usando scorecards de puntos en 2026.

  Investigando salieron cuatro cosas que no sabía:
  - Lending Club publica las solicitudes **rechazadas** (~27M). Casi ningún
    dataset público las trae, y sin ellas no se puede enseñar reject inference.
  - En Freddie Mac, la amortización anticipada compite con el impago como evento:
    que te devuelvan el dinero antes **también es una pérdida**. Riesgos
    competitivos, no clasificación binaria.
  - La literatura dice que el reject inference a menudo **no** mejora el
    scorecard. Otro resultado incómodo que habrá que reportar tal cual.
  - El EU AI Act clasifica el scoring de crédito a personas físicas como Anexo III
    (alto riesgo). El deadline era el 2-ago-2026 y el Digital Omnibus (Reglamento
    2026/1744, DOUE 24-jul-2026) lo movió a **2-dic-2027**. De hace un mes.

  Ingeniería: paquete `creditrisk` (config, plotting, data.german), los 6
  notebooks migrados a imports en vez de rutas `"../data/"`, tests que protegen
  las cifras publicadas, CI en verde, Makefile. Reejecutados los 6: AUC 0.803,
  KS 0.522, coste 123 — nada se movió.
- Qué se rompió o me sorprendió: **el repo tenía cero commits.** Cinco semanas de
  trabajo existían solo en el portátil, con un remoto configurado que nunca había
  usado. También: los 6 notebooks apuntaban a un kernel (`credit-risk-scoring`)
  que solo existe en mi máquina — cualquiera que los abriera recibía "kernel not
  found". Dos bugs invisibles desde dentro y obvios desde fuera.
- Siguiente paso concreto: fontanería de datos (registry + fetch + doctor) y
  empezar la Parte II con el post de la economía del préstamo — de dónde sale de
  verdad la matriz de costes 5:1.

## 2026-08-27 (5) — sesión larga
- Qué me proponía: Semana 5 — cerrar el roadmap v1 con un LLM que traduzca las
  razones SHAP de la Semana 4 en un credit memo en lenguaje natural.
- Qué hice / aprendí: `notebooks/05_llm_credit_memo.ipynb`. Elegido Ollama +
  Qwen2.5:7b-instruct en local (gratis sin matices, reproducible sin API key,
  de sobra para una tarea de estructura→prosa en un Mac con 24GB de RAM).
  Instalado Ollama vía Homebrew (`brew services start ollama` para que corra
  como servicio), modelo descargado (4.7GB). Prompt de sistema con reglas
  estrictas: solo usar las razones dadas, nunca citar sexo/nacionalidad como
  justificación aunque aparecieran en los datos, cerrar siempre con el
  disclaimer de que es un borrador para revisión humana. Añadida una
  comprobación explícita de atributos protegidos (`personal_status_sex`,
  `foreign_worker`) antes de generar cualquier memo — en los tres casos
  guardados no aparecieron, pero la comprobación queda ahí para cuando sí
  aparezcan. Los tres memos generados (aprobación clara, rechazo claro, caso
  límite) siguieron las reglas sin fallos: no inventaron datos, no mencionaron
  jerga de ML, cerraron con el disclaimer exacto pedido. Guardados en
  `data/credit_memos.json`.
- Qué se rompió o me sorprendió: lo bien que Qwen2.5:7b siguió instrucciones
  estrictas de formato y contenido a la primera, sin necesitar iterar el
  prompt — para una tarea acotada como esta (traducir estructura a prosa, no
  razonar), un modelo local de 7B fue de sobra.
- Siguiente paso concreto: ninguno pendiente del roadmap v1 (Semanas 0-5
  completas). Posibles extensiones futuras, sin comprometer fecha: dataset
  Home Credit Default Risk, auditoría de fairness más rigurosa, validación
  con split train/val/test estricto.

## 2026-08-27 (4) — sesión larga
- Qué me proponía: Semana 4 — explicabilidad con SHAP sobre el GBM guardado en
  la Semana 3, tanto a nivel global como por solicitante individual.
- Qué hice / aprendí: `notebooks/04_shap_explicabilidad.ipynb`. `TreeExplainer`
  sobre el XGBoost — exacto para árboles, no una aproximación. El beeswarm
  global coincide con lo que ya veníamos viendo: `checking_account_status`
  sigue siendo la variable con más peso (mismo resultado que la exploración de
  la Semana 0, los coeficientes de la Semana 1 y el `gain` de la Semana 3 —
  cuatro vistas distintas, misma historia). Waterfall plots para tres casos
  (aprobación clara, rechazo claro, caso límite en el umbral 0.25 de la
  Semana 2). Construida `top_reasons()` para extraer las variables con más
  peso por solicitante en formato reutilizable, y guardadas para los tres
  casos en `data/sample_shap_reasons.json`, listo para la Semana 5.
- Qué se rompió o me sorprendió: uno de los tres casos elegidos (\"rechazo
  claro\", score 0.593) resultó ser en realidad un `good` mal clasificado por
  el modelo — no lo cambié, lo dejé como está, porque es justo el tipo de
  ejemplo honesto que vale la pena mostrar en el post (SHAP explica *por qué*
  el modelo decidió lo que decidió, no si acertó).
- Siguiente paso concreto: Semana 5 — LLM que traduzca
  `data/sample_shap_reasons.json` a un credit memo en lenguaje natural, cierre
  del proyecto.

## 2026-08-27 (3) — sesión larga
- Qué me proponía: Semana 3 — probar LightGBM y XGBoost y compararlos contra la
  baseline de regresión logística con las mismas métricas de la Semana 2 (AUC,
  KS, coste al umbral óptimo).
- Qué hice / aprendí: `notebooks/03_gradient_boosting.ipynb`. Reproducido el
  split exacto de la Semana 1 (verificado con un `assert` contra el test set
  guardado), separado un split de validación interno al train para early
  stopping sin tocar el test. Categóricas pasadas como `category` dtype — los
  árboles no necesitan one-hot. Resultado: **la regresión logística gana en
  las tres métricas** (AUC 0.803 vs. 0.775 LightGBM / 0.757 XGBoost; KS 0.522
  vs. 0.410 / 0.404; coste óptimo 123 vs. 143 / 137). Instalado también
  `libomp` vía Homebrew — LightGBM en Mac no arranca sin esa librería del
  sistema, el pip install solo no basta. Guardado XGBoost (mejor de los dos
  GBM) en `models/best_gbm.joblib` para la Semana 4, aunque no sea el modelo
  ganador — la Semana 4 es sobre SHAP con árboles, no sobre desplegar el mejor
  modelo de hoy.
- Qué se rompió o me sorprendió: que el boosting perdiera, y no por poco. Es un
  resultado incómodo si uno espera "modelo más complejo = mejor", pero
  perfectamente explicable: dataset pequeño (600 filas de train tras separar
  validación) y ya limpio, con poco margen para que el boosting explote no
  linealidades y bastante superficie para sobreajustar. Buena lección para el
  post: reportar el resultado real, no el esperado.
- Siguiente paso concreto: Semana 4 — SHAP sobre el GBM guardado, explicar
  predicciones individuales.

## 2026-08-27 (2) — sesión larga
- Qué me proponía: evaluación seria del baseline — calibración, KS y matriz de
  costes (Semana 2), sin reentrenar nada, reusando el modelo de la Semana 1.
- Qué hice / aprendí: `notebooks/02_evaluacion_costes.ipynb`. Curva de
  calibración + Brier score (razonable, curva pegada a la diagonal salvo ruido
  esperable con 250 filas de test). KS = 0.522 (rango "bueno/muy bueno" según
  la regla de bolsillo de la industria). Matriz de costes 5:1 del dataset
  (falso negativo = aprobar a un `bad`, cuesta 5x más que un falso positivo):
  barrido de umbrales de 0.01 a 0.99, coste mínimo en umbral ≈0.25 (coste 123)
  vs. coste 193 en el umbral por defecto 0.5 — una reducción de ~36% del coste
  total en test, solo moviendo dónde se corta. Con ese umbral, el recall de
  `bad` sube de 0.55 a 0.83 (a costa de precision en `good`). El AUC no cambia
  (sigue siendo 0.803) — es la misma prueba de que AUC y "buena decisión de
  negocio" son cosas relacionadas pero no idénticas.
- Qué se rompió o me sorprendió: lo grande que fue la reducción de coste
  (36%) solo por mover el umbral, sin tocar el modelo. También noté — y lo dejé
  anotado explícitamente en el notebook — que elegir el umbral óptimo en el
  mismo test set donde se reporta el coste es un poco optimista; en producción
  eso se haría con un set de validación aparte. Con 1000 filas totales no salía
  a cuenta partir en tres para esta iteración, pero es una simplificación real,
  no cosmética.
- Siguiente paso concreto: Semana 3 — LightGBM/XGBoost, comparar AUC, KS y coste
  al umbral óptimo contra esta baseline de regresión logística.

## 2026-08-27 — sesión larga
- Qué me proponía: primer modelo — regresión logística baseline con AUC (Semana 1).
- Qué hice / aprendí: `notebooks/01_baseline_logreg.ipynb`. Split estratificado
  75/25, pipeline de `StandardScaler` + `OneHotEncoder` para no meter data leakage
  del test en el escalado, `LogisticRegression` de sklearn. AUC en test: 0.803.
  Con umbral 0.5 el recall de `bad` es 0.55 (precision 0.64) — el modelo prefiere
  jugar seguro con la clase minoritaria, tal cual se esperaba tras ver el
  desbalanceo 70/30 en la Semana 0. Los coeficientes con más peso coinciden con
  lo que ya había salido explorando categóricas a ojo (`checking_account_status`
  en cabeza) — buena señal de que exploración y modelo cuentan la misma historia.
  Guardado el pipeline entrenado y las predicciones de test en `models/` para
  no reentrenar en la Semana 2.
- Qué se rompió o me sorprendió: nada roto. Lo que sí llama la atención es lo
  directo que resulta ver *en el modelo* el mismo problema que ya se intuía
  *en el dato* — el desbalanceo de clase no es una curiosidad de EDA, se traduce
  1:1 en un recall pobre de la clase que más importa (impago).
- Siguiente paso concreto: Semana 2 — calibración, curva KS, y aplicar la matriz
  de costes 5:1 documentada en el dataset para mover el umbral de decisión más
  allá del 0.5 por defecto.

## 2026-08-26 — sesión larga
- Qué me proponía: arrancar el proyecto — framing y primera carga/exploración
  del dataset German Credit (Semana 0).
- Qué hice / aprendí: `notebooks/00_exploracion_german_credit.ipynb`. Descargado
  el dataset original de UCI (`german.data` + `german.doc`), decodificados los
  códigos categóricos (`A11`, `A34`...) a texto legible con un diccionario sacado
  de la documentación. 1000 solicitantes, 20 atributos, sin nulos. Target 70%
  good / 30% bad, y el dataset trae documentada una matriz de costes 5:1
  (clasificar un mal pagador como bueno es 5x peor que al revés) — apunte clave
  para más adelante. `checking_account_status` salió como la categórica más
  informativa a ojo, con una relación contraintuitiva con el impago. Dataframe
  decodificado guardado en `data/processed_german_credit.csv`.
- Qué se rompió o me sorprendió: que "sin cuenta corriente" (`no checking
  account`) tuviera *menor* tasa de impago que tener cuenta con saldo bajo —
  contraintuitivo a primera vista, probablemente confundido con el tipo de
  cliente detrás de esa categoría.
- Siguiente paso concreto: Semana 1 — baseline con regresión logística y AUC
  sobre `data/processed_german_credit.csv`.
