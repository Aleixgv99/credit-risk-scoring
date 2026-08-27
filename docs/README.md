# docs/

## `roadmap.html` — el mapa del curso

Página visual con las 7 partes, las 23 entregas y qué desbloquea cada dataset.
Sirve de post de anuncio de la serie, de landing y de pieza para LinkedIn.

**Publicado en:** https://claude.ai/code/artifact/46bf395a-fead-4651-a4bc-04e0ad1ceec7

Es privado por defecto; se comparte desde el menú de la propia página.

### Cómo actualizarlo

Cada vez que se publique un post hay que tocar dos cosas en la fila
correspondiente de `roadmap.html`:

1. Cambiar `<span class="pill wip">En curso</span>` por
   `<span class="pill done">Publicado</span>`.
2. Envolver el título en un enlace al artículo de Substack.

Y luego republicar **a la misma URL**. Desde Claude Code:

> Actualiza el roadmap en `docs/roadmap.html` y republícalo a
> https://claude.ai/code/artifact/46bf395a-fead-4651-a4bc-04e0ad1ceec7

Lo importante es pasar esa URL. Si se publica sin ella desde otra conversación,
se crea un artifact nuevo con otro enlace en vez de actualizar este — y el enlace
que ya esté circulando en Substack o LinkedIn se queda apuntando a la versión
vieja.

### Notas de diseño

- Estética de libro mayor: el objeto central del riesgo de crédito es la
  scorecard, una tabla de puntos que un comité firma.
- Azul = buen pagador, rojo = impago. Misma paleta que los notebooks, para que
  el mapa y el código hablen el mismo idioma.
- Tipografías: Spectral (títulos), IBM Plex Sans (texto), IBM Plex Mono
  (numerales tabulares).
- La franja "la pregunta cambia en cada parte" es lo que convierte el mapa en un
  argumento y no en un índice: muestra que lo que se le exige al modelo se
  desplaza de *¿discrimina?* a *¿es legal?*.
