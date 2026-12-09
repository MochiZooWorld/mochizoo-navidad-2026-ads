"""Descarga el principio de cada archivo de la hoja maestra SIN credenciales y comprueba que es un MP4/JPG real."""
import json, time, urllib.request
from pathlib import Path

hoja = json.loads(Path("MOCHIZOO_NAVIDAD_2026_ADS/hoja_maestra.json").read_text(encoding="utf-8"))
filas, ok, mal = [], 0, 0
for a in hoja["anuncios"]:
    for campo, tipo in (("url_9x16", "mp4"), ("url_4x5", "mp4"), ("portada_9x16", "jpg"), ("portada_4x5", "jpg")):
        url = a.get(campo)
        if not url:
            continue
        estado, ctype, tam, firma = "error", "", "", False
        try:
            req = urllib.request.Request(url, headers={"Range": "bytes=0-63", "User-Agent": "verificador-mochizoo"})
            with urllib.request.urlopen(req, timeout=60) as r:
                b = r.read(64)
                estado, ctype = r.status, r.headers.get("Content-Type", "")
                tam = (r.headers.get("Content-Range", "") or "").split("/")[-1]
                firma = (b[4:8] == b"ftyp") if tipo == "mp4" else b[:3] == b"\xff\xd8\xff"
        except Exception as e:
            estado = str(e)[:60]
        bueno = firma and str(estado) in ("200", "206")
        ok += bueno; mal += (not bueno)
        filas.append(f"| {'✅' if bueno else '❌'} | {url.rsplit('/', 1)[-1]} | {estado} | {ctype} | {tam} |")
informe = [f"# Verificación de enlaces", "", f"Fecha: {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}",
           f"Resultado: {ok} correctos, {mal} con error (comprobado sin iniciar sesión, leyendo la firma del archivo).", "",
           "| | Archivo | Estado | Content-Type | Tamaño (bytes) |", "| --- | --- | --- | --- | --- |"] + filas
Path("VERIFICACION.md").write_text("\n".join(informe) + "\n", encoding="utf-8")
print(informe[3])
