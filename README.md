# MochiZoo · Navidad 2026 · Creativos para Meta Ads

Solo contiene los archivos finales autorizados para publicidad. Cada anuncio tiene su versión 9:16 y 4:5 y su portada.

```
MOCHIZOO_NAVIDAD_2026_ADS/
├── hoja_maestra.csv          ← una fila por anuncio (ambos formatos en la misma fila)
├── hoja_maestra.json         ← lo mismo en JSON
├── BLOQUE_01_EMOCION_INFANCIA/
│   ├── 9x16/  4x5/  portadas/  metadatos.json
├── BLOQUE_02_REGALOS_PERSONALIZACION/
│   ├── 9x16/  4x5/  portadas/  metadatos.json
├── BLOQUE_03_CONFIANZA_NOVEDADES/
│   ├── 9x16/  4x5/  portadas/  metadatos.json
└── BLOQUE_04_ALEMANIA/
    ├── 9x16/  4x5/  portadas/  metadatos.json
```

## Enlaces

- URL directa de un MP4 (la que necesita Meta): `https://raw.githubusercontent.com/MochiZooWorld/mochizoo-navidad-2026-ads/main/MOCHIZOO_NAVIDAD_2026_ADS/<BLOQUE>/<9x16|4x5>/<archivo>.mp4`
- Página de vista previa: la misma ruta con `https://github.com/MochiZooWorld/mochizoo-navidad-2026-ads/blob/main/…`
- Las URLs directas solo funcionan sin iniciar sesión mientras el repositorio sea público.

## Añadir un bloque nuevo

1. Crear `MOCHIZOO_NAVIDAD_2026_ADS/BLOQUE_XX_NOMBRE/` con `9x16/`, `4x5/`, `portadas/` y `metadatos.json`.
2. Ejecutar `python3 herramientas/generar_hoja.py` para regenerar la hoja maestra.
3. Al subir la hoja, GitHub Actions comprueba todos los enlaces sin credenciales y deja el resultado en `VERIFICACION.md`.
