# Skill: Caza de fallos silenciosos

**Cuándo usarla:** Cuando algo 'funciona' pero los datos no cuadran, o un proceso dejó de reportar.

- Un servicio vivo no es un servicio trabajando: verifica la salida, no el proceso.
- Revisa registros detenidos, colas sin consumir y errores tragados por un `except` vacío.
- Compara lo esperado contra lo real con un conteo independiente.
- Reproduce el fallo antes de corregirlo; si no se reproduce, no se cierra.
