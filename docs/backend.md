# Backend de conversión

La API inicial es `convert_video(source, destination, tools, fps=None)`.
Usa FPS nominales del resumen o fallback explícitamente advertido. Decodifica
entrada y salida, compara cantidad de frames, resolución, codec y FPS de salida.
AVI y MKV utilizan copia directa. Los tests extraen el flujo JPEG para comparar
sus bytes con el original sintético.

La publicación utiliza un hard link atómico dentro del directorio de destino:
no sobrescribe archivos existentes. Sistemas sin soporte de hard links (por
ejemplo FAT/exFAT) fallarán de forma segura; usar un destino NTFS o ext4 por ahora.
No se requiere que la tarjeta SD soporte hard links.

Pendientes: progreso, cancelación, MP4, validación estructural JPEG independiente
del demuxer, duración explícita, comparación de paquetes en cada conversión,
informes persistentes y validación con grabaciones reales.
