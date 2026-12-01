# Roadmap

- **Fase 0 — Inicialización** (en curso): arquitectura, reglas para agentes, documentación,
  `pyproject.toml`, CI de tests, estrategia de licencias.
- **Fase 1 — Backend:** localización de FFmpeg/FFprobe, lectura de metadatos, conversión a AVI y MKV
  (copia directa), validación, tests unitarios e integración con fixtures sintéticos.
- **Fase 2 — GUI:** selección de archivos/carpeta, lotes, progreso, cancelación, resultados.
- **Fase 3 — Distribución:** PyInstaller onedir, `release.yml`, ZIP portable, SHA256, licencias,
  pruebas de la distribución (incl. Windows 10 x64).
- **Fase 4 — Diagnóstico científico:** análisis del CSV, intervalos, jitter, FPS efectivo,
  latencias, percentiles, memoria, informes y gráficos.
- **Fase 5 — Avanzado:** recuperación de grabaciones incompletas, timestamps variables, otros
  formatos OpenMV, configuración de protocolos, integración con análisis de comportamiento.

Siguiente paso propuesto: Fase 1, empezando por `ffmpeg.py` (localización + verificación) y `metadata.py`.
