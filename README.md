# ArduinCam

Conversión, validación y análisis de videos experimentales obtenidos con cámaras OpenMV.

> **Estado: Fase 0 (inicialización).** Aún no existe la aplicación funcional ni releases.

## Motivación científica
Las grabaciones AVI generadas por la biblioteca `mjpeg` nativa de OpenMV presentaron falta de
índice `idx1`, FPS y duraciones erróneos en cabecera, archivos incompletos y desconexiones USB.
Se usa un grabador alternativo `MJPEG_RAW`; ArduinCam convierte esos archivos a formatos
estándar sin perder información y sin ocultar problemas de adquisición.

## Formato MJPEG_RAW
Archivo `.mjpeg` con imágenes JPEG consecutivas (SOI `FF D8` … EOI `FF D9`), sin contenedor, índice,
FPS ni tiempos. Archivos asociados opcionales:

```
recording_0001.mjpeg            # dato original: nunca se modifica
recording_0001_frames.csv       # tiempos por frame
recording_0001_events.log       # eventos
recording_0001_summary.txt      # clave=valor (frames_written, fps_target, file_size, ...)
```

Configuración habitual: OpenMV4P-H7, QVGA 320×240, GRAYSCALE, 15 FPS, JPEG calidad 80, 15 min
(13500 frames). Los tests sintéticos no equivalen a una validación con cámara real.

## Características previstas
- AVI/MJPEG (predeterminado) y MKV/MJPEG por copia directa; MP4/H.264 con recompresión con pérdida (avisada).
- Validación: decodificación completa, conteo de frames con FFprobe, comparación con `summary.txt`.
- Estados distintos: convertido, validado estructuralmente, decodificado completo, inconsistencias
  temporales, incompleto, fallido.
- Interfaz gráfica en español (Tkinter), conversión por lotes, sin sobrescrituras.
- Sin telemetría ni Internet.

## Instalación para desarrolladores
```bash
python3.12 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest && ruff check . && mypy
```
Requiere FFmpeg/FFprobe del sistema (para los futuros tests de integración).

## Uso, descarga de releases y advertencias
Pendiente (Fases 2–3). La distribución para usuarios finales será un ZIP portable de Windows x64
con FFmpeg incluido; no requerirá Python ni línea de comandos. La compatibilidad con Windows 10 x64
es un objetivo **aún no validado**.

## Limitaciones conocidas
Solo existe el esqueleto del paquete. No hay conversor, validador ni GUI todavía.

## Licencias
Código propio: Apache-2.0 (ver `LICENSE`). Terceros y FFmpeg: ver [`docs/licensing.md`](docs/licensing.md).