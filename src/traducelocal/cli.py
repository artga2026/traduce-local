import argparse, json, sys
from pathlib import Path
from .core import translate, render_markdown, cargar_glosario_csv

def main(argv=None):
    p = argparse.ArgumentParser(prog="traduce-local",
        description="Glosario comercial ES/IT/EN local; marca las palabras sin traducción.")
    p.add_argument("texto", help="frase a traducir")
    p.add_argument("--de", default="es", choices=["es", "it", "en"])
    p.add_argument("--a", default="it", choices=["es", "it", "en"])
    p.add_argument("--glosario", help="CSV extra con columnas es,it,en")
    p.add_argument("--json", action="store_true", help="salida JSON")
    a = p.parse_args(argv)
    extra = cargar_glosario_csv(Path(a.glosario).read_text(encoding="utf-8")) if a.glosario else None
    r = translate(a.texto, a.de, a.a, extra)
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else render_markdown(r))
    return 1 if r["dudosas"] else 0

if __name__ == "__main__":
    sys.exit(main())
