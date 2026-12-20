"""TraduceLocal: glosario comercial ES/IT/EN, marca lo que no conoce."""
import csv, io, re

# (es, it, en) — términos comerciales y de boletas/catálogos
GLOSARIO = [
    ("factura vencida", "fattura scaduta", "overdue invoice"),
    ("factura", "fattura", "invoice"),
    ("vencimiento", "scadenza", "due date"),
    ("precio", "prezzo", "price"),
    ("descuento", "sconto", "discount"),
    ("envío gratis", "spedizione gratuita", "free shipping"),
    ("envío", "spedizione", "shipping"),
    ("stock disponible", "disponibilità in magazzino", "in stock"),
    ("sin stock", "esaurito", "out of stock"),
    ("cliente", "cliente", "customer"),
    ("proveedor", "fornitore", "supplier"),
    ("pago en cuotas", "pagamento a rate", "payment in installments"),
    ("cuota", "rata", "installment"),
    ("recibo de sueldo", "busta paga", "payslip"),
    ("impuesto", "imposta", "tax"),
    ("total a pagar", "totale da pagare", "total due"),
    ("catálogo", "catalogo", "catalog"),
    ("producto", "prodotto", "product"),
    ("devolución", "reso", "return"),
    ("garantía", "garanzia", "warranty"),
    ("gracias por su compra", "grazie per il suo acquisto", "thank you for your purchase"),
    ("buenos días", "buongiorno", "good morning"),
    ("hola", "ciao", "hello"),
    ("gracias", "grazie", "thank you"),
    ("por favor", "per favore", "please"),
]
IDIOMAS = {"es": 0, "it": 1, "en": 2}

def cargar_glosario_csv(texto):
    extra = []
    for f in csv.DictReader(io.StringIO(texto)):
        if f.get("es") and f.get("it") and f.get("en"):
            extra.append((f["es"].strip().lower(), f["it"].strip(), f["en"].strip()))
    return extra

def translate(texto, de="es", a="it", glosario_extra=None):
    if de not in IDIOMAS or a not in IDIOMAS:
        raise ValueError(f"idioma no soportado: {de}->{a} (es/it/en)")
    glosario = list(GLOSARIO) + list(glosario_extra or [])
    pares = sorted(((g[IDIOMAS[de]], g[IDIOMAS[a]]) for g in glosario),
                   key=lambda p: -len(p[0]))
    resultado, dudosas, i, bajo = [], [], 0, texto.lower()
    while i < len(texto):
        if texto[i].isspace() or texto[i] in ".,;:!?¡¿()":
            resultado.append(texto[i]); i += 1; continue
        for origen, destino in pares:
            if bajo.startswith(origen, i) and (i + len(origen) >= len(texto) or not texto[i + len(origen)].isalpha()):
                resultado.append(destino); i += len(origen); break
        else:
            m = re.match(r"[^\s.,;:!?¡¿()]+", texto[i:])
            palabra = m.group(0)
            resultado.append(f"[?{palabra}]"); dudosas.append(palabra); i += len(palabra)
    return {"traduccion": "".join(resultado), "dudosas": dudosas, "de": de, "a": a}

def render_markdown(r):
    out = [r["traduccion"]]
    if r["dudosas"]:
        out.append(f"\n⚠️ Sin glosario (revisar): {', '.join(r['dudosas'])}")
    return "\n".join(out)
