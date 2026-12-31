# Contribuir a Toto Kit

1. Abre un issue describiendo el problema o la mejora, con un ejemplo concreto.
2. Trabaja con el propio flujo del kit: especificación, plan, tareas, verificación.
3. Sin dependencias nuevas sin justificar: el kit debe seguir corriendo en una
   computadora modesta con solo la biblioteca estándar.
4. Toda skill o agente nuevo va en español, original y con límites claros.
5. Corre las pruebas antes de proponer el cambio:

```bash
python3 -m unittest discover -s tests -v
```
