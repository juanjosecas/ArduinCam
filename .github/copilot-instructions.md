# Instrucciones para GitHub Copilot

Reglas completas en [`AGENTS.md`](../AGENTS.md); léelas antes de modificar código. Esenciales:

- Python 3.12, `pathlib`, `logging`, type hints, docstrings públicas, funciones pequeñas.
- Biblioteca estándar primero; no añadir dependencias sin justificarlo.
- FFmpeg/FFprobe: solo `subprocess` con listas de argumentos, nunca `shell=True`.
- Nunca modificar, borrar ni sobrescribir datos experimentales; usar archivos temporales.
- Metadatos `clave=valor`: sin `eval`.
- GUI (Tkinter/ttk) en español, sin bloquear el hilo principal; lógica independiente de la GUI.
- Compatible con Windows y Linux. Sin telemetría ni acceso a Internet en uso normal.
- Ejecutar `pytest`, `ruff check .` y `mypy` tras cambios; no inventar resultados.
- No crear tags/releases ni hacer push sin autorización explícita.
- Actualizar documentación y `docs/decisions.md` cuando corresponda.
