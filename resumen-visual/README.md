# Resumen visual

`construir_ecg.py` genera `_resumen-visual.html`, la plantilla del tablero interactivo que abre el documento. La celda Python que está justo antes de «# Introducción» en `index.qmd` reemplaza en cada render el marcador `/*__DATOS__*/null` por las cifras calculadas desde las hojas (procesos por año, amenazas y ciencia abierta). Las demás cifras del tablero (convocatorias, demandas territoriales, grupos, posgrados, MEGIR, género y patentes) son las que el texto da escritas: si cambian en el texto, hay que cambiarlas en `construir_ecg.py`.

```bash
python resumen-visual/construir_ecg.py <ruta a cuadernos-reproducibles-crc000/_templates/resumen-visual/construir.py> _resumen-visual.html
quarto render        # con freeze: auto, borra _freeze/index si solo cambió la plantilla
```

El generador reutiliza el CSS y el JavaScript del resumen visual de la serie de Cuadernos Reproducibles (CRC000).
