# Contribuir

1. Lee `AGENTS.md`, `ROADMAP.md` y `docs/decisions.md`.
2. Entorno: `python3.12 -m venv .venv`, activar, `pip install -e ".[dev]"`.
3. Antes de enviar cambios: `pytest`, `ruff check .`, `mypy`.
4. Reglas clave: no modificar datos originales, sin `shell=True`, sin `eval`, sin datos
   experimentales reales en el repositorio, compatibilidad Windows/Linux.
5. Documenta decisiones relevantes en `docs/decisions.md` y cambios en `CHANGELOG.md`.
