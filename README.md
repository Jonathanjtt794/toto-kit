# Toto Kit

**Plano antes que código.** Un kit ligero y en español para trabajar con
agentes de IA (Codex, Gemini u otros) sin que empiecen a programar a lo loco:
primero la especificación, luego el plan, las tareas, la implementación y la
verificación con evidencia.

Creado por **Jonathan Toto Temich**. Proyecto original, escrito desde cero.

## Filosofía

1. **Plano antes que código.** Si el plano no está cerrado, se pregunta.
2. **Verificar antes de afirmar.** Precios, límites y resultados se comprueban
   en la fuente; lo no verificado se marca como tal.
3. **Ligero por diseño.** Python solo con biblioteca estándar, sin
   dependencias. Pensado para computadoras modestas: un trabajo pesado a la vez.
4. **Números con evidencia.** Una meta es una meta a probar, no una promesa.
5. **Aprobación por muestra.** Nada se publica ni pasa a producción sin que el
   dueño apruebe la muestra exacta.

## Instalación

Requiere Python 3.9 o superior. Sin dependencias.

```bash
git clone https://github.com/Jonathanjtt794/toto-kit.git
cd toto-kit
pip install -e .
```

O sin instalar, desde la carpeta del repo:

```bash
PYTHONPATH=src python3 -m totokit.cli --help
```

## Uso paso a paso

Dentro de la carpeta de tu proyecto:

```bash
totokit init --nombre "Mi proyecto"     # crea CONSTITUCION.md y el estado
totokit spec "Panel de cobros"          # especificación: qué y por qué
# ... cierras las dudas abiertas en specs/001-panel-de-cobros/especificacion.md
totokit plan                            # plan técnico
totokit tasks                           # tareas ordenadas por dependencia
# ... implementas tarea por tarea y marcas - [x] al terminar cada una
totokit verify                          # revisa fases y tareas; genera verificacion.md
totokit status                          # estado general del proyecto
```

`verify` regresa código de salida 1 si falta alguna fase o quedan tareas
pendientes: no se da por terminado lo que no está terminado. Ningún comando
sobrescribe un archivo que ya existe.

## Ejemplo

```bash
mkdir demo && cd demo
totokit init --nombre "Demo"
totokit spec "Cobros CoDi para técnicos a domicilio"
totokit plan
totokit tasks
totokit status
```

Resultado:

```
demo/
├── CONSTITUCION.md
├── .totokit.json
└── specs/
    └── 001-cobros-codi-para-tecnicos-a-domicilio/
        ├── especificacion.md
        ├── plan.md
        └── tareas.md
```

## Skills y agentes

- `skills/` — 9 skills originales en Markdown, listas para cargar solo las que
  la tarea necesita: planificación, revisión de código, fallos silenciosos,
  seguridad, pruebas, verificación de números, contexto ligero, contenido viral
  y legal práctico en México (checklist antes de publicar y plantillas
  borrador de aviso de privacidad y términos).
- `agents/` — 5 roles con límites claros: planner, programador, revisor,
  probador y seguridad.

Están pensados para frentes reales: trading solo en simulación hasta tener
métricas, cobros donde cada negocio cobra directo a su cuenta, y contenido
que se publica solo con aprobación por muestra y etiqueta oficial de IA.

## Estructura del repo

```
toto-kit/
├── src/totokit/        # CLI (cli.py) y plantillas propias (templates.py)
├── tests/              # pruebas con unittest, sin dependencias
├── skills/             # skills en Markdown
├── agents/             # roles de agente en Markdown
├── pyproject.toml
├── README.md
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE             # MIT
```

## Pruebas

```bash
python3 -m unittest discover -s tests -v
```

## Publicar tu copia en GitHub

```bash
# 1. Crea el repositorio vacío en github.com (sin README ni licencia,
#    ya vienen en este proyecto), por ejemplo: toto-kit
# 2. Conecta y sube:
git remote add origin https://github.com/Jonathanjtt794/toto-kit.git
git branch -M main
git push -u origin main
```

## Licencia

MIT. Ver [LICENSE](LICENSE).
