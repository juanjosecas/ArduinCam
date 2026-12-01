# Registro de decisiones técnicas

- **D1** Layout `src/` con paquete `arduincam`; setuptools; sin dependencias en runtime.
- **D2** Python 3.12 mínimo; Tkinter/ttk para la GUI.
- **D3** Licencia Apache-2.0 conservada del repositorio inicial. Ver `licensing.md`.
- **D4** CI: `tests.yml` desde Fase 0 (Linux y Windows). `release.yml` se difiere a la Fase 3,
  cuando exista algo que empaquetar y se decidan binarios FFmpeg (LGPL/GPL, versión, checksum).
- **D5** `openmv/README.md` es un marcador; el grabador validado se incorporará después.

## Pendientes
- Variante de FFmpeg a distribuir y su procedencia.
- Esquema de nombres de salida y política de colisiones (propuesta: sufijo numérico, nunca sobrescribir).
