"""Genera la hoja maestra (CSV y JSON) a partir de las carpetas de cada bloque.

Cada bloque tiene su carpeta con 9x16/, 4x5/, portadas/ y metadatos.json.
Para añadir un bloque nuevo basta con crear su carpeta con esos elementos y volver a ejecutar:
    python3 herramientas/generar_hoja.py
"""
import csv, json, os, subprocess
from pathlib import Path

REPO = "MochiZooWorld/mochizoo-navidad-2026-ads"
RAMA = "main"
RAIZ = Path(__file__).resolve().parent.parent / "MOCHIZOO_NAVIDAD_2026_ADS"
RAW = f"https://raw.githubusercontent.com/{REPO}/{RAMA}/MOCHIZOO_NAVIDAD_2026_ADS/"
WEB = f"https://github.com/{REPO}/blob/{RAMA}/MOCHIZOO_NAVIDAD_2026_ADS/"
CAMPOS = ["bloque", "mercado", "idioma", "concepto_id", "concepto", "hook", "texto_hook", "guion", "publico", "argumento",
          "duracion_s", "archivo_9x16", "url_9x16", "pagina_9x16", "archivo_4x5", "url_4x5", "pagina_4x5",
          "portada_9x16", "portada_4x5", "observaciones"]


def duracion(p):
    try:
        return round(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)])), 2)
    except Exception:
        return None


filas = []
for meta in sorted(RAIZ.glob("BLOQUE_*/metadatos.json")):
    m = json.loads(meta.read_text(encoding="utf-8"))
    carpeta = meta.parent
    rel = carpeta.name + "/"
    for a in m["anuncios"]:
        base = f"MZ_NAV_{a['idioma'][:2].upper()}_{a['bloque']}_{a['concepto_id']}_{a['hook']}"
        f9, f4 = f"{base}_9x16.mp4", f"{base}_4x5.mp4"
        p9, p4 = carpeta / "9x16" / f9, carpeta / "4x5" / f4
        if not (p9.exists() and p4.exists()):
            raise SystemExit(f"Falta un formato de {base}")
        c9, c4 = f"PORTADA_{base}_9x16.jpg", f"PORTADA_{base}_4x5.jpg"
        fila = dict(a)
        fila.update(duracion_s=duracion(p9), archivo_9x16=f9, url_9x16=RAW + rel + "9x16/" + f9, pagina_9x16=WEB + rel + "9x16/" + f9,
                    archivo_4x5=f4, url_4x5=RAW + rel + "4x5/" + f4, pagina_4x5=WEB + rel + "4x5/" + f4,
                    portada_9x16=RAW + rel + "portadas/" + c9 if (carpeta / "portadas" / c9).exists() else "",
                    portada_4x5=RAW + rel + "portadas/" + c4 if (carpeta / "portadas" / c4).exists() else "")
        filas.append({k: fila.get(k, "") for k in CAMPOS})

with open(RAIZ / "hoja_maestra.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.DictWriter(fh, fieldnames=CAMPOS)
    w.writeheader(); w.writerows(filas)
(RAIZ / "hoja_maestra.json").write_text(json.dumps(dict(campaña="MochiZoo Navidad 2026", total_anuncios=len(filas), anuncios=filas),
                                                   ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{len(filas)} anuncios en la hoja maestra")
