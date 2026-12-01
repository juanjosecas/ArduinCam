# AGENTS.md — Reglas persistentes para agentes de programación

Referencia general para cualquier agente (Copilot, etc.) que trabaje en ArduinCam.
Las instrucciones esenciales para Copilot están en `.github/copilot-instructions.md`.

## Proyecto
ArduinCam convierte, valida y (en el futuro) analiza videos experimentales `MJPEG_RAW`
(JPEG concatenados, sin contenedor) grabados con cámaras OpenMV. Usuarios finales: personal
de laboratorio sin experiencia en programación. UI en español; código y mensajes técnicos
internos en inglés. Ver `README.md`, `ROADMAP.md`, `docs/decisions.md`.

## Proceso
- Leer la documentación existente e inspeccionar el repositorio antes de modificar o crear archivos.
- No reemplazar implementaciones funcionales sin justificación.
- Simplicidad y mantenibilidad; evitar abstracciones innecesarias.
- No agregar dependencias sin justificar su necesidad (priorizar biblioteca estándar).
- Consultar documentación oficial ante dudas sobre APIs.
- Ejecutar tests (`pytest`, `ruff check .`, `mypy`) tras modificar código. No inventar resultados.
- Actualizar documentación cuando cambie una funcionalidad.
- Registrar decisiones técnicas relevantes en `docs/decisions.md`.
- Informar errores, limitaciones y pruebas pendientes.

## Estilo de código
- Python 3.12, type hints cuando aporten claridad, `pathlib` para rutas, `logging` para diagnóstico.
- Docstrings en funciones públicas; funciones pequeñas con responsabilidades separadas.
- Compatibilidad Windows y Linux (rutas con espacios, Unicode, redes).
- Separación estricta: GUI / conversión / validación / metadatos / configuración / diagnóstico.
  Conversión y validación deben funcionar sin la GUI.

## Seguridad e integridad (obligatorio)
- Preservar siempre los datos experimentales originales: nunca modificarlos ni borrarlos.
- Nunca sobrescribir archivos sin autorización explícita; usar temporales y publicar al finalizar.
- Sin `shell=True` ni comandos por concatenación de strings; usar listas de argumentos.
- Sin `eval` para metadatos (`clave=valor` se interpreta con parsers seguros).
- Sin telemetría, sin envío de datos ni requerir Internet en uso normal; sin descargar binarios en runtime.
- No incluir credenciales, secretos ni datos experimentales reales en el repositorio.
- No modificar archivos de adquisición OpenMV (`openmv/`) sin solicitud específica.
- No declarar íntegro un archivo solo porque FFmpeg generó salida; distinguir estados de validación.
- No ocultar frames perdidos ni modificar silenciosamente los FPS experimentales.

## Git
- No crear tags ni publicar releases sin autorización explícita.
- No hacer push ni operaciones destructivas sobre el repositorio sin que se pida.
