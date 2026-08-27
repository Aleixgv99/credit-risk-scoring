# Trampas del dataset de Lending Club

Notas de referencia. **Leer antes de escribir el post 7.** Son los errores que invalidan
un modelo de Lending Club sin que salte ninguna alarma: el AUC sube, todo parece ir bien,
y el modelo no vale nada.

## 1. Columnas que filtran el resultado (data leakage)

El principio: **una variable solo puede usarse si existía en el momento de tomar la
decisión.** Lending Club mezcla en el mismo fichero datos de la solicitud con datos del
comportamiento posterior del préstamo. Usar los segundos para predecir impago es hacer
trampa: le estás contando al modelo el final de la película.

Columnas a excluir, y por qué:

| Columna | Por qué filtra |
|---|---|
| `grade`, `sub_grade` | Es la decisión de riesgo **de Lending Club**. Si la usas, tu modelo aprende a copiar su scorecard, no a predecir impago |
| `int_rate` | Se deriva del grade. Mismo problema, un paso más allá |
| `issue_d` | Fecha de emisión: solo existe si el préstamo fue aprobado |
| `funded_amnt`, `funded_amnt_inv` | Cuánto se financió de verdad. Posterior a la decisión |
| `out_prncp`, `out_prncp_inv` | Principal pendiente. Es estado actual del préstamo |
| `total_pymnt`, `total_pymnt_inv` | Lo pagado hasta hoy |
| `total_rec_prncp`, `total_rec_int`, `total_rec_late_fee` | Principal, intereses y comisiones cobrados |
| `recoveries`, `collection_recovery_fee` | Recuperado **tras** el impago. Filtración total |
| `last_pymnt_d`, `last_pymnt_amnt` | Último pago |
| `next_pymnt_d` | Próximo pago programado |
| `last_credit_pull_d` | Consulta de bureau posterior a la originación |
| `debt_settlement_flag` y derivadas | Solo existe si hubo problemas |

Regla mental para dudar de una columna: *¿esto lo sabría el banco antes de firmar?* Si la
respuesta es no, fuera.

`grade` e `int_rate` merecen un párrafo aparte en el post: son la tentación más grande
porque son enormemente predictivas — precisamente porque **son ya un modelo de riesgo**.
Usarlas convierte el ejercicio en "predecir lo que predijo Lending Club".

## 2. Préstamos `Current`: sesgo de supervivencia

`loan_status` tiene siete valores: `Fully Paid`, `Charged Off`, `Current`,
`Late (31-120 days)`, `Late (16-30 days)`, `In Grace Period`, `Default`.

**`Current` significa "todavía pagando": no se sabe cómo acaba.** Meterlos como "buenos"
infla artificialmente la clase buena y sesga el modelo, porque los préstamos jóvenes aún no
han tenido tiempo de impagar.

Opciones:
- **Excluirlos** y quedarse con resultados cerrados (`Fully Paid` / `Charged Off`). Simple,
  y es lo que hace casi todo el mundo.
- **Tratarlos como censurados** y usar análisis de supervivencia. Más correcto y es
  exactamente lo que hace la Parte IV del curso — buen gancho para enlazar los posts.

## 3. Ventana de observación incompleta

Un préstamo a 36 meses emitido hace 8 meses **no puede** haber impagado a 24 meses todavía.
Si mezclas cosechas recientes con antiguas, las recientes parecen mejores por pura falta de
tiempo.

La práctica estándar: excluir las cosechas que no tengan la ventana de observación completa
(típicamente 24 meses para préstamos a 36). Y hacer el split train/test **por tiempo**, no
aleatorio: entrenar con cosechas antiguas y validar con posteriores, que es como funciona de
verdad en producción.

Un split aleatorio sobre datos con dimensión temporal es otra forma sutil de filtración:
estás entrenando con el futuro.

## 4. El fichero de rechazadas tiene otra forma

Las rechazadas (~27 M) traen **~9 columnas** frente a las ~151 de las aceptadas: importe
solicitado, fecha, título del préstamo, risk score, ratio deuda/ingresos, código postal,
estado, antigüedad laboral y policy code.

Consecuencia para el post 10 (reject inference): **solo se puede trabajar con el
solapamiento**, que es muy pequeño. No es un defecto del ejercicio, es la realidad del
problema: de quien rechazas sabes muy poco, y por eso inferir su comportamiento es difícil.
Conviene decirlo explícitamente en el post en vez de disimularlo.

## 5. Qué no es este dataset

Lending Club es P2P lending estadounidense de 2007-2018, no un banco. Implicaciones:
- La población está autoseleccionada (gente que acude a P2P, no a su banco).
- No hay relación previa con el cliente ni datos de cuenta corriente — que en German Credit
  resultó ser la variable más predictiva.
- La empresa cambió sus criterios de aceptación varias veces en ese periodo: hay *drift* de
  población incorporado en los datos.

Nada de esto lo invalida como material didáctico, pero conviene decirlo antes de que lo diga
un lector.

---

Fuente de la lista de columnas filtradas: análisis publicados sobre el dataset, recogidos en
`docs/bibliografia.md`. Verificar contra el diccionario de datos oficial de Lending Club al
escribir el post.
