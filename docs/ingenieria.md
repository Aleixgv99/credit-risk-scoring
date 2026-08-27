# La ingeniería del proyecto, explicada

Este documento existe para que dentro de tres meses puedas releerlo sin recordar nada y
entender **por qué** cada pieza está donde está. No es una referencia de comandos: cada
sección responde primero "¿por qué existe esto?" y solo después "¿cómo se usa?".

Contexto: el proyecto va a durar ~6 meses y 23 entregas publicadas. Casi todo lo que hay aquí
es una respuesta a esa duración. Para un notebook de fin de semana, nada de esto haría falta.

---

## 1. Por qué hay tests

### El problema que resuelven

Has publicado en internet que el AUC de tu baseline es **0,803** y que la regresión logística
le gana al gradient boosting. Eso ya no es un número en tu portátil: es una **afirmación
pública**.

Dentro de cuatro meses, scikit-learn sacará una versión que cambia un valor por defecto —el
solver de `LogisticRegression`, el comportamiento de `OneHotEncoder`, lo que sea—. Tu notebook
seguirá ejecutándose sin error. Simplemente dará 0,79 en lugar de 0,803.

Sin tests, te enteras cuando un lector te lo dice en los comentarios.

Ese es el problema. No es "tener buenas prácticas": es **que un número publicado se mueva sin
que nadie se dé cuenta**.

### Qué es un test, en concreto

Un fichero de Python con funciones que empiezan por `test_`. Cada una ejecuta algo y afirma
que el resultado es el esperado con `assert`. Si la afirmación falla, el test falla y te
enteras.

```python
def test_baseline_auc(baseline):
    y_test, proba = baseline
    assert roc_auc_score(y_test, proba) == pytest.approx(0.803, abs=0.003)
```

`pytest.approx(0.803, abs=0.003)` significa "0,803 con tolerancia de ±0,003". No se usa
igualdad exacta con decimales porque el orden de las operaciones en coma flotante puede variar
entre versiones sin que nada esté mal. La tolerancia distingue *ruido numérico* de *cambio
real de comportamiento*.

Se lanzan todos con `make test`.

### Los dos ficheros que hay ahora

**`tests/test_published_numbers.py`** — el importante. Protege las cuatro cifras publicadas:
AUC 0,803, KS 0,522, coste 193→123 en umbral 0,25, y que la logística gane a ambos GBM.

Un detalle de diseño que importa: **reentrena el modelo desde cero** en lugar de cargar
`models/baseline_logreg.joblib`. Dos razones:

1. `models/` no está en git (ver §6), así que en CI no existe: el test tiene que poder
   construirlo.
2. Si leyera el pickle, estaría comprobando que *un fichero guardado hace meses* sigue dando
   0,803 — lo cual es trivialmente cierto y no protege nada. Lo que quieres verificar es que
   **el código, con las dependencias de hoy, sigue produciendo esa cifra**.

El test de boosting está marcado `@pytest.mark.slow` y usa `pytest.importorskip`, así que se
salta solo si LightGBM o XGBoost no están instalados. Eso permite que alguien sin `libomp`
pueda ejecutar el resto.

**`tests/test_german.py`** — el contrato del módulo de carga. Comprueba cosas como: que los
13 diccionarios de decodificación cubren todas las categóricas, que no queda ningún valor sin
decodificar (ningún `A11` suelto, que sería señal de un mapping incompleto), que la etiqueta
es coherente, y que `load_german()` reproduce exactamente el CSV que generó el notebook 00.

### Lo que sí merece un test, y lo que no

La regla del proyecto: **se testea lo que tiene una respuesta correcta conocida.**

Eso encaja de forma casi milagrosa con el riesgo de crédito, porque el dominio está lleno de
fórmulas con valores de referencia publicados. Cuando llegue la Parte V:

- **Basilea IRB**: la correlación de activos debe valer 0,24 cuando PD→0 y 0,12 cuando PD→1,
  y `RWA = 12,5 × K × EAD`. Hay tablas publicadas de `(PD, LGD, M) → RW%` en documentos del
  BCBS que sirven de verdad de referencia.
- **WOE**: un bin situado en la tasa media de impago debe dar WOE = 0. Y hay una propiedad
  preciosa: si ajustas una logística sobre una única variable transformada a WOE, el
  coeficiente debe salir ≈ 1 y el intercepto ≈ log-odds de la población. Un solo `assert`
  que verifica que has entendido la transformación.
- **Scorecard**: doblar las odds debe mover el score exactamente `pdo` puntos. Una línea que
  caza todos los errores de escalado.
- **Umbral óptimo**: con calibración perfecta, el corte que minimiza coste es
  `C_FP / (C_FP + C_FN)`. Para tu matriz 5:1 eso es exactamente **1/6 ≈ 0,167**.

  (Tu notebook 02 encontró 0,25 sobre 250 filas. La diferencia es ruido muestral más
  calibración imperfecta — y ese hueco entre la teoría y el dato es un párrafo excelente para
  el post. El test te dice lo que debería pasar; el notebook enseña que no pasó.)

Lo que **no** se testea: gráficos, exploración, umbrales de calidad del modelo más allá de las
cifras publicadas, y **el porcentaje de cobertura**. Nada de exigir "80 % de coverage": eso
premia escribir tests inútiles para subir un número.

---

## 2. Qué es el Makefile

### El problema

Los comandos reales de este proyecto son largos:

```bash
uv run pytest --nbmake notebooks/00_exploracion_german_credit.ipynb notebooks/01_baseline_logreg.ipynb ...
uv export --no-hashes --no-emit-project --extra boosting --extra explain --extra llm
```

Nadie recuerda eso. Ni tú dentro de dos semanas.

### Qué es

`make` es una herramienta antigua (años 70) que originalmente compilaba C, pero que hoy se usa
sobre todo como **índice de comandos del proyecto**. El fichero `Makefile` define *targets*:
un nombre corto y las órdenes que ejecuta.

```makefile
test:  ## Tests rápidos
	uv run pytest -q
```

Escribes `make test` y ejecuta esa línea. Ya está. No hay más magia.

Dos detalles de sintaxis que confunden si no lo has visto:
- **La indentación tiene que ser un tabulador**, no espacios. Es la peculiaridad más
  irritante de make y la causa del 90 % de los errores al editarlo.
- `.PHONY: test lint ...` declara que esos targets no son ficheros. Sin eso, si algún día
  existiera un fichero llamado `test`, make pensaría que ya está hecho y no haría nada.

### Los targets que hay

| Comando | Qué hace | Cuándo lo usas |
|---|---|---|
| `make sync` | Crea/actualiza el entorno e instala `creditrisk` en modo editable | Al clonar, o al añadir una dependencia |
| `make test` | Tests rápidos | Antes de cada commit |
| `make test-all` | Tests + ejecuta los notebooks 00-04 enteros | Antes de publicar un post |
| `make lint` | Comprueba estilo con ruff | Antes de commitear |
| `make fmt` | **Corrige** el estilo automáticamente | Cuando lint se queja |
| `make notebooks` | Reejecuta los 6 notebooks en orden y regenera `models/` | Tras clonar, o tras cambiar el código compartido |
| `make requirements.txt` | Regenera `requirements.txt` desde el lockfile | Cuando cambian las dependencias |
| `make clean` | Borra `models/`, cachés | Para empezar de cero |
| `make help` | Lista todos los targets | Cuando no te acuerdas |

`make help` funciona con un truco: extrae con `grep` las líneas que tienen `## comentario` y
las imprime. Por eso cada target lleva su descripción en la misma línea — es documentación que
no puede desincronizarse del código.

---

## 3. Qué hace CI y por qué el cron de los lunes

### El problema

`make test` comprueba que funciona **en tu portátil**, con tus versiones instaladas y tus
ficheros locales. No dice nada sobre si funcionaría en la máquina de otra persona.

Y tú vas a publicar un repo que la gente va a clonar.

### Qué es CI

*Continuous Integration*: un servidor que, cada vez que haces push, arranca una máquina
limpia, clona el repo, instala todo desde cero y ejecuta las comprobaciones. Si algo falla,
te avisa.

En GitHub se llama GitHub Actions y se configura en `.github/workflows/ci.yml`. Es gratis
para repositorios públicos.

Lo valioso no es que ejecute los tests — eso ya lo haces tú. Es que los ejecuta **en un
entorno limpio**, lo que detecta la clase de fallo que es invisible desde dentro: un fichero
que existe solo en tu máquina, una dependencia que instalaste hace meses y olvidaste declarar,
una ruta absoluta que se te coló.

### Qué ejecuta el nuestro

1. `ruff check` y `ruff format --check` — estilo.
2. `pytest -q` — los 11 tests.
3. **Los notebooks 00-04 ejecutados de punta a punta** con `nbmake`. Esto es lo que garantiza
   que tus notebooks publicados siguen funcionando de verdad, no solo que el código auxiliar
   compila.

El notebook 05 se excluye porque necesita Ollama y un modelo de 4,7 GB, que no cabe en CI.
Ese es precisamente el motivo de que el Paso 3 pendiente incluya `llm/client.py` con
degradación elegante: cuando exista, el 05 también entrará en CI usando los memos
pre-generados.

### El cron de los lunes

```yaml
schedule:
  - cron: "0 6 * * 1"
```

Eso ejecuta CI todos los lunes a las 6:00 UTC aunque no hayas tocado nada.

¿Por qué? Porque el modo típico de fallo aquí **no lo causas tú**: lo causa que una
dependencia saque una versión nueva. Si eso pasa un martes y tú no haces push hasta el
domingo, te enteras el domingo — con el post a medio escribir.

Con el cron te enteras el lunes por la mañana, con la semana entera por delante. Es una
inversión de cero esfuerzo que compra tranquilidad durante seis meses.

---

## 4. Por qué `uv` y no pip o conda

### El problema con pip a secas

`pip install pandas` instala *la versión de pandas que haya hoy*. Si un lector clona tu repo
dentro de seis meses, se instala otra versión distinta, y tus cifras publicadas pueden no
reproducirse. "Funciona en mi máquina" empieza justo ahí.

### Qué es uv

Un gestor de paquetes y entornos escrito en Rust, de los autores de ruff. Hace lo mismo que
`pip` + `venv` + `pyenv`, pero mucho más rápido y con una diferencia importante: mantiene un
**lockfile**.

### Qué es `uv.lock` y por qué se versiona

`pyproject.toml` dice lo que *quieres*: "pandas 2.2 o superior".

`uv.lock` registra lo que *realmente se instaló*: pandas 3.0.5, numpy 2.4.6, y las otras 130
dependencias transitivas, cada una con su versión exacta.

Cuando alguien hace `uv sync`, uv lee el lock e instala **exactamente esas versiones**. Es lo
que hace que tu entorno y el suyo sean el mismo. Por eso `uv.lock` está commiteado: es la
garantía real de reproducibilidad, no un artefacto temporal.

### Los "extras"

En `pyproject.toml` verás esto:

```toml
[project.optional-dependencies]
boosting = ["lightgbm>=4.3", "xgboost>=2.1"]
explain  = ["shap>=0.46"]
llm      = ["ollama>=0.3"]
```

Son grupos opcionales. `uv sync` instala solo lo básico; `uv sync --extra boosting` añade
LightGBM y XGBoost.

**El motivo es concreto y lo sufriste tú:** LightGBM en macOS no arranca sin `libomp`, una
librería de sistema que se instala con Homebrew. Si LightGBM fuera una dependencia obligatoria,
cualquiera que clonara el repo sin `libomp` recibiría un error de importación en el primer
notebook. Como es un extra, los notebooks 00-02 y 04 funcionan igual y solo el 03 pide algo
más.

### Y `requirements.txt`, ¿para qué sigue estando?

Es un fichero **generado**, no editado a mano (lleva una cabecera que lo dice). Existe porque
Google Colab y Streamlit Community Cloud saben leer `requirements.txt` pero no `uv.lock`. Como
un lector de Substack es bastante probable que quiera abrir un notebook en Colab, merece la
pena mantenerlo. Se regenera con `make requirements.txt`.

---

## 5. Qué significa la estructura `src/`

### El problema que resuelve

Antes, tus notebooks hacían esto:

```python
df = pd.read_csv("../data/processed_german_credit.csv")
```

Esa ruta es relativa **al directorio desde el que se ejecuta el notebook**. Funciona cuando lo
abres en Jupyter desde `notebooks/`. Se rompe cuando lo ejecuta pytest desde la raíz, o
nbmake en CI, o Quarto al renderizar el sitio. Y se rompe de forma confusa, con un
`FileNotFoundError` que no dice que el problema sea el directorio de trabajo.

Ahora hacen esto:

```python
from creditrisk.config import DATA
df = pd.read_csv(DATA / "processed_german_credit.csv")
```

`DATA` es una ruta **absoluta**, calculada a partir de dónde está instalado el paquete. Da
igual desde dónde ejecutes.

### Qué es un "install editable"

`pyproject.toml` declara que este repo es un paquete Python llamado `creditrisk`, cuyo código
está en `src/creditrisk/`. Al hacer `make sync`, se instala en modo **editable**: Python
aprende dónde está el código, pero no lo copia.

La consecuencia práctica: editas `src/creditrisk/config.py`, y el cambio está disponible
inmediatamente en los notebooks, en pytest y en la futura app. Sin reinstalar, sin
`sys.path.append("..")`, sin trucos.

### La regla de cuándo el código sale del notebook

Esta es la decisión de criterio más importante del proyecto, y es **pedagógica**, no técnica:

> **Los notebooks son la narrativa; `src/` es el vocabulario.**
>
> Una función pasa al paquete solo cuando **(a)** un segundo notebook la necesita, o **(b)**
> es una fórmula con respuesta verificable. Si no, se queda **a la vista** en el notebook.

El ejemplo vivo: `CODE_MAPS` (el diccionario que traduce `A11` → `"< 0 DM"`) sigue estando
inline en el notebook 00, aunque también exista en `creditrisk.data.german`. ¿Por qué la
duplicación aparente? Porque **ese notebook enseña la decodificación**. Si lo escondes tras un
import, el post que trata sobre decodificar datos ya no muestra cómo se decodifican. Habrías
optimizado el código y roto la lección.

El ritmo correcto a lo largo del curso es:

> El post N deriva la fórmula a la vista → el post termina diciendo "esto ahora vive en
> `creditrisk.features.woe`" → el post N+1 la importa.

Por eso el paquete tiene hoy solo tres módulos y no veinticinco carpetas vacías. **Crece
detrás de la escritura, nunca por delante.**

---

## 6. Las decisiones, y lo que se descartó

Documentar lo descartado importa tanto como lo elegido: te ahorra volver a plantearte lo
mismo dentro de tres meses.

### `models/` no se versiona

Los `.joblib` son *pickles*: objetos de Python serializados. Tres problemas:

1. **Se rompen entre versiones.** Un pickle de scikit-learn 1.5 puede no cargarse en la 1.8.
   Commitearlos promete una reproducibilidad que no es real.
2. **Cambian en cada ejecución**, aunque el resultado sea idéntico. Cada `make notebooks`
   generaría un diff binario ilegible.
3. **Son regenerables** en menos de un minuto con `make notebooks`.

El coste: quien clone el repo y abra directamente el notebook 04 recibirá un error, porque
espera artefactos del 03. Es asumible y está documentado en el README ("ejecuta los notebooks
en orden"). La alternativa —commitear binarios que se reescriben solos— establece un mal
hábito desde el día uno.

### Licencia dual: MIT para el código, CC BY 4.0 para la prosa

Son dos cosas distintas con necesidades distintas. El código quiere reutilizarse sin fricción
(MIT). La prosa quiere **atribución**: si alguien traduce tus posts o da clase con ellos, que
se te cite.

Se descartó **CC BY-NC** (no comercial) deliberadamente: bloquearía usos legítimos —un curso
de pago, una traducción en una publicación— sin que tú captures nada a cambio. Lo que ganas
publicando en abierto es reputación, y eso lo da la atribución, no la restricción.

### ruff excluye `notebooks/`

Ruff es el linter/formateador (también en Rust, muy rápido). Está configurado para revisar
`src/`, `tests/` y `scripts/`, pero **no** los notebooks.

Motivo: los notebooks son **prosa publicada**. Ruff se quejaba de 20 cosas en ellos —imports
"sin usar", líneas de más de 100 caracteres—. Pero en un notebook didáctico, importar `numpy`
sin usarlo puede ser deliberado (enseñar qué importarías normalmente), y reformatear celdas
significa **republicar contenido que la gente ya ha leído**.

Se lintea lo que tiene que ser *correcto*; no se lintea lo que tiene que ser *legible*.

### Lo que se rechazó a propósito

| Herramienta | Por qué no |
|---|---|
| **DVC** (versionado de datos) | Tus datos son snapshots públicos inmutables, no un pipeline que evoluciona. DVC exige un remoto (factura de S3), un segundo modelo mental, y un `dvc pull` que muchos lectores fallarán. URL + checksum + script de descarga cubre el 95 % |
| **Git LFS** | El plan gratuito da 1 GB de ancho de banda **al mes entre todos los clones**. Si la serie funciona, se rompe para todo el mundo a la vez, y rompe los forks en silencio. Para ficheros grandes, un GitHub Release es mejor |
| **Docker como vía principal** | Añade una capa que la mayoría de lectores no quiere atravesar para abrir un notebook. `uv sync` es más rápido y más accesible |
| **MLflow / experiment tracking** | Vas a entrenar del orden de 30 modelos en todo el curso. Un CSV en `results/` y un DataFrame bastan. MLflow es infraestructura para equipos que corren miles |
| **Airflow / Prefect / Dagster** | No hay pipelines en producción. No hay nada que orquestar |
| **FastAPI + Docker para el capstone** | La app puede importar el motor de decisión directamente. Dos despliegues donde basta uno |
| **`mypy --strict`** | Coste alto, beneficio bajo en código de análisis. Si acaso, anotar `capital/` y `metrics/` sin exigirlo en CI |
| **Gate de cobertura** | Premia escribir tests inútiles. Se testea lo que tiene respuesta correcta, y punto |

---

## 7. Glosario

| Término | Qué es |
|---|---|
| **uv** | Gestor de paquetes y entornos. Sustituye a pip + venv + pyenv, y es mucho más rápido |
| **lockfile** (`uv.lock`) | Registro de las versiones exactas instaladas. Lo que hace reproducible el entorno |
| **install editable** | Instalar tu propio código de forma que Python lo encuentre, pero editándolo directamente sin reinstalar |
| **extra** | Grupo opcional de dependencias (`uv sync --extra boosting`) |
| **ruff** | Linter (busca errores y malos hábitos) y formateador de Python |
| **linter** | Programa que revisa el código sin ejecutarlo, buscando errores probables y estilo inconsistente |
| **pytest** | El framework de tests de Python. Ejecuta las funciones que empiezan por `test_` |
| **fixture** | Función que prepara datos compartidos por varios tests. `baseline` en `test_published_numbers.py` entrena el modelo una vez y lo reutiliza |
| **nbmake** | Plugin de pytest que ejecuta notebooks enteros y falla si alguna celda da error |
| **CI** | Servidor que ejecuta las comprobaciones automáticamente en una máquina limpia tras cada push |
| **kernelspec** | Metadato del notebook que dice qué intérprete de Python usar. El tuyo apuntaba a un kernel local; por eso daba "kernel not found" a cualquier otra persona |
| **joblib / pickle** | Formato para guardar objetos de Python (modelos entrenados) en disco. Frágil entre versiones |
| **jupytext** | Herramienta que empareja un `.ipynb` con un `.py` legible, para que git muestre diffs útiles. **Pendiente**, hacia el post 8 |
| **DuckDB** | Base de datos analítica en proceso, sin servidor. Procesa ficheros grandes sin cargarlos en memoria. **Pendiente**, para Freddie Mac |
| **Quarto** | Generador de sitios estáticos que renderiza notebooks. **Pendiente**, hacia el post 8 |

---

## 8. Qué falta

Por orden:

1. **Fontanería de datos** (Paso 3): `registry.yaml` con URLs y checksums, `creditrisk fetch`
   para descargar datasets, `creditrisk doctor` para diagnosticar el entorno, y
   `llm/client.py` con degradación elegante para que el notebook 05 funcione sin Ollama.
2. **jupytext + sitio Quarto**, hacia el post 8, cuando una lista plana de notebooks empiece
   a doler y los outputs embebidos empiecen a pesar en git.
3. **Tests de fórmulas financieras** (`test_basel.py`, `test_woe.py`, `test_scorecard.py`,
   `test_profit.py`), que aterrizan con los posts que crean cada módulo.
4. **La app del motor de decisión**, en las últimas semanas.

Nada de esto se construye por adelantado. Cada pieza llega con el post que la necesita.
