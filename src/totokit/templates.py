"""Plantillas propias de Toto Kit. Todo el texto es original."""

CONSTITUCION = """# Constitución del proyecto: {nombre}

Reglas que ningún agente ni persona rompe sin autorización explícita del dueño.

## Principios

1. **Plano antes que código.** Ninguna función se programa sin especificación,
   plan y tareas escritos. Si el plano no está cerrado, se pregunta, no se adivina.
2. **Verificar antes de afirmar.** Precios, límites, cuotas y resultados se
   comprueban en la fuente antes de decirlos. Lo no verificado se marca como tal.
3. **Ligero por diseño.** Sin dependencias innecesarias. Debe correr en una
   computadora modesta sin saturarla: un trabajo pesado a la vez.
4. **Números con evidencia.** Toda mejora se demuestra con datos fuera de
   muestra y con costos incluidos. Una meta no es una promesa.
5. **Seguridad primero.** Nunca se reciben ni se mueven fondos de terceros;
   cada negocio cobra directo a su cuenta. Las claves nunca van en el chat,
   en fotos ni en el repositorio.
6. **Aprobación por muestra.** Nada se publica ni se pone en producción sin
   que el dueño vea y apruebe la muestra exacta. El contenido generado con IA
   lleva siempre su etiqueta oficial.

## Límites duros

- Sistemas de trading: solo simulación (shadow/backtest) hasta que el dueño
  autorice lo contrario con métricas en la mano. No relajar filtros ni
  umbrales sin evidencia.
- Cobros: solo métodos autorizados y verificados; nunca prometer lo que el
  procesador no permite.
- Contenido: personajes originales, sin copiar obra ajena, sin bajar la calidad.

## Cómo se trabaja

Especificación -> plan -> tareas -> implementación -> verificación.
Cada fase deja un archivo. Si algo falla, se dice qué falló y cuál es el rodeo,
en el mismo mensaje.
"""

ESPECIFICACION = """# Especificación: {titulo}

- Fecha: {fecha}
- Estado: borrador

## Qué se quiere y por qué

<!-- Describe el problema y el resultado buscado, sin hablar de tecnología. -->

## Para quién

<!-- Quién lo usa y en qué momento. -->

## Alcance

### Incluye
-

### No incluye
-

## Criterios de aceptación

- [ ] <!-- Condición comprobable 1 -->
- [ ] <!-- Condición comprobable 2 -->

## Dudas abiertas

- <!-- Pregunta que hay que cerrar antes del plan -->
"""

PLAN = """# Plan técnico: {titulo}

- Fecha: {fecha}

## Enfoque

<!-- Cómo se resuelve, en pocas líneas. -->

## Piezas

| Pieza | Responsabilidad | Archivo o módulo |
|---|---|---|
|  |  |  |

## Riesgos y cómo se cubren

- Riesgo: <!-- ... --> -> Mitigación: <!-- ... -->

## Qué se prueba y cómo

- <!-- Prueba, dato de entrada y resultado esperado -->

## Fuera de alcance en esta versión

-
"""

TAREAS = """# Tareas: {titulo}

- Fecha: {fecha}

Ordenadas por dependencia. Una tarea = un cambio comprobable.

## Fase 1: base
- [ ] T1. <!-- ... -->

## Fase 2: función principal
- [ ] T2. <!-- ... -->

## Fase 3: verificación
- [ ] T3. Correr las pruebas y registrar el resultado
- [ ] T4. Revisar contra los criterios de aceptación de la especificación
"""

VERIFICACION = """# Verificación: {titulo}

- Fecha: {fecha}

## Criterios de aceptación

| Criterio | ¿Cumple? | Evidencia |
|---|---|---|
|  |  |  |

## Pruebas corridas

- Comando:
- Resultado:

## Números comprobados

<!-- Fuente y fecha de cada cifra afirmada. Lo no verificado se marca. -->

## Pendientes y riesgos conocidos

-
"""
