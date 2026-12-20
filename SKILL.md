# TraduceLocal — skill para agentes

## Cuándo
- El usuario necesita traducir términos comerciales ES/IT/EN (catálogos, boletas, clientes).
- Cuando una traducción automática podría inventar un término legal/comercial.

## Cómo
1. Ejecutá: `PYTHONPATH=src python3 -m traducelocal "frase" --de es --a it`
2. Entregá la traducción y avisá las palabras marcadas [?...].
3. Nunca completes una dudosa adivinando: pedí el término o agregalo al glosario CSV.

Sin nube, sin claves, sin enviar datos fuera de la máquina.
