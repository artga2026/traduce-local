# TraduceLocal

**ES** — Glosario comercial ES/IT/EN local para catálogos, boletas y mensajes a clientes: traduce las frases conocidas y marca con [?palabra] lo que no conoce, nunca adivina. Diccionario editable por CSV.
Sin nube, sin claves, sin dependencias: Python 3 stdlib, todo local.

**EN** — Local ES/IT/EN business glossary for catalogs, bills and customer messages: translates known phrases and marks unknown words with [?word], never guesses. Editable CSV dictionary.
No cloud, no API keys, no dependencies: Python 3 stdlib, fully local.

**IT** — Glossario commerciale ES/IT/EN locale per cataloghi, bollette e messaggi ai clienti: traduce le frasi note e marca con [?parola] ciò che non conosce, mai indovina. Dizionario CSV modificabile.
Nessun cloud, nessuna chiave, nessuna dipendenza: Python 3 stdlib, tutto in locale.

## Uso / Usage / Uso

```bash
pip install .
traduce-local "factura vencida" --de es --a it
traduce-local "envío gratis" --de es --a en --glosario examples/glosario.csv
# sin instalar:
PYTHONPATH=src python3 -m traducelocal "factura vencida" --de es --a it
```

## Ejemplo / Example / Esempio

```text
$ traduce-local "factura vencida, gracias" --de es --a it
fattura scaduta, grazie
```

Código de salida 1 si quedan palabras dudosas marcadas.

Tests: `python3 -m unittest discover -s tests`.

## Límites honestos / Honest limits / Limiti onesti

No es un traductor general: es un glosario comercial controlado. Lo que no está en el diccionario se marca, no se inventa; agregá tus términos al CSV.

Creado con ARTGA, el sistema multiagente de Gaston, dirigido por Muse.
Licencia MIT.
