# Licencias

## Código propio
Apache-2.0 (ya presente en `LICENSE`). Se mantiene: es libre, permisiva y compatible con
distribuir FFmpeg como programa separado (invocado por `subprocess`, no enlazado).

## FFmpeg / FFprobe (decisiones pendientes)
- Se usan como ejecutables externos, no enlazados al código.
- Compilaciones **LGPL**: preferibles si no se necesita libx264. MJPEG copy (AVI/MKV) no requiere GPL.
- Compilaciones **GPL** (con libx264, necesarias para MP4/H.264): imponen obligaciones GPL al
  redistribuir el binario (texto de licencia, aviso y oferta/acceso al código fuente correspondiente).
- Pendiente decidir: ¿distribuir build LGPL (sin MP4/H.264) o GPL (con MP4)? ¿qué proveedor
  confiable y versión fija, con SHA256 verificado?
- Obligaciones a documentar por release: licencias en `licenses/`, procedencia y versión exacta
  del binario, enlace al código fuente correspondiente. Incluir un binario no exime de estas obligaciones.

## Otras dependencias
Python/Tkinter (PSF), PyInstaller (GPL con excepción para binarios generados). Revisar al
añadir dependencias.
