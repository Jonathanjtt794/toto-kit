"""CLI de Toto Kit. Solo biblioteca estándar de Python.

Flujo: init -> spec -> plan -> tasks -> (implementar) -> verify.
Cada fase deja un archivo Markdown en el proyecto destino.
"""

import argparse
import json
import re
import sys
import unicodedata
from datetime import date
from pathlib import Path

from . import __version__
from .templates import CONSTITUCION, ESPECIFICACION, PLAN, TAREAS, VERIFICACION

ESTADO = ".totokit.json"
CARPETA_SPECS = "specs"


def slug(texto):
    """Convierte un título en nombre de carpeta seguro."""
    normalizado = unicodedata.normalize("NFKD", texto)
    ascii_ = normalizado.encode("ascii", "ignore").decode("ascii").lower()
    limpio = re.sub(r"[^a-z0-9]+", "-", ascii_).strip("-")
    return limpio or "sin-titulo"


def leer_estado(raiz):
    ruta = raiz / ESTADO
    if not ruta.exists():
        return None
    return json.loads(ruta.read_text(encoding="utf-8"))


def guardar_estado(raiz, estado):
    (raiz / ESTADO).write_text(
        json.dumps(estado, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


def exigir_proyecto(raiz):
    estado = leer_estado(raiz)
    if estado is None:
        raise SystemExit(
            "No hay proyecto Toto Kit aquí. Corre primero: totokit init"
        )
    return estado


def carpeta_actual(raiz, estado):
    actual = estado.get("actual")
    if not actual:
        raise SystemExit("No hay especificación activa. Crea una: totokit spec \"Título\"")
    return raiz / CARPETA_SPECS / actual


def escribir_si_no_existe(ruta, contenido):
    if ruta.exists():
        print(f"Ya existe, no se toca: {ruta}")
        return False
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(contenido, encoding="utf-8")
    print(f"Creado: {ruta}")
    return True


def cmd_init(args):
    raiz = Path(args.ruta).resolve()
    raiz.mkdir(parents=True, exist_ok=True)
    nombre = args.nombre or raiz.name
    estado = leer_estado(raiz) or {"nombre": nombre, "actual": None, "contador": 0}
    estado["nombre"] = nombre
    guardar_estado(raiz, estado)
    escribir_si_no_existe(
        raiz / "CONSTITUCION.md", CONSTITUCION.format(nombre=nombre)
    )
    (raiz / CARPETA_SPECS).mkdir(exist_ok=True)
    print(f"Proyecto '{nombre}' listo en {raiz}")
    print('Siguiente paso: totokit spec "Título de lo que quieres construir"')
    return 0


def cmd_spec(args):
    raiz = Path(args.ruta).resolve()
    estado = exigir_proyecto(raiz)
    estado["contador"] = int(estado.get("contador", 0)) + 1
    carpeta = f"{estado['contador']:03d}-{slug(args.titulo)}"
    destino = raiz / CARPETA_SPECS / carpeta
    destino.mkdir(parents=True, exist_ok=True)
    escribir_si_no_existe(
        destino / "especificacion.md",
        ESPECIFICACION.format(titulo=args.titulo, fecha=date.today().isoformat()),
    )
    estado["actual"] = carpeta
    estado.setdefault("titulos", {})[carpeta] = args.titulo
    guardar_estado(raiz, estado)
    print(f"Especificación activa: {carpeta}")
    print("Cierra las dudas abiertas y luego corre: totokit plan")
    return 0


def _generar(args, archivo, plantilla, siguiente):
    raiz = Path(args.ruta).resolve()
    estado = exigir_proyecto(raiz)
    carpeta = carpeta_actual(raiz, estado)
    titulo = estado.get("titulos", {}).get(estado["actual"], estado["actual"])
    escribir_si_no_existe(
        carpeta / archivo,
        plantilla.format(titulo=titulo, fecha=date.today().isoformat()),
    )
    print(siguiente)
    return 0


def cmd_plan(args):
    return _generar(args, "plan.md", PLAN, "Siguiente paso: totokit tasks")


def cmd_tasks(args):
    return _generar(
        args, "tareas.md", TAREAS,
        "A implementar tarea por tarea. Al terminar: totokit verify",
    )


def cmd_verify(args):
    raiz = Path(args.ruta).resolve()
    estado = exigir_proyecto(raiz)
    carpeta = carpeta_actual(raiz, estado)
    titulo = estado.get("titulos", {}).get(estado["actual"], estado["actual"])
    escribir_si_no_existe(
        carpeta / "verificacion.md",
        VERIFICACION.format(titulo=titulo, fecha=date.today().isoformat()),
    )
    faltantes = [
        nombre
        for nombre in ("especificacion.md", "plan.md", "tareas.md")
        if not (carpeta / nombre).exists()
    ]
    tareas = carpeta / "tareas.md"
    pendientes = hechas = 0
    if tareas.exists():
        texto = tareas.read_text(encoding="utf-8")
        pendientes = texto.count("- [ ]")
        hechas = texto.count("- [x]") + texto.count("- [X]")
    print(f"Verificación de {estado['actual']}:")
    print(f"  Tareas hechas: {hechas} | pendientes: {pendientes}")
    if faltantes:
        print(f"  Faltan fases: {', '.join(faltantes)}")
        return 1
    if pendientes:
        print("  Aún hay tareas pendientes: no se da por terminado.")
        return 1
    print("  Plano completo y tareas cerradas. Registra la evidencia en verificacion.md")
    return 0


def cmd_status(args):
    raiz = Path(args.ruta).resolve()
    estado = exigir_proyecto(raiz)
    print(f"Proyecto: {estado.get('nombre')}")
    specs = sorted(p.name for p in (raiz / CARPETA_SPECS).glob("*") if p.is_dir())
    if not specs:
        print("Sin especificaciones todavía.")
    for nombre in specs:
        marca = "*" if nombre == estado.get("actual") else " "
        fases = [
            f for f in ("especificacion", "plan", "tareas", "verificacion")
            if (raiz / CARPETA_SPECS / nombre / f"{f}.md").exists()
        ]
        print(f" {marca} {nombre}: {', '.join(fases)}")
    return 0


def construir_parser():
    parser = argparse.ArgumentParser(
        prog="totokit",
        description="Toto Kit: plano antes que código.",
    )
    parser.add_argument("--version", action="version", version=f"totokit {__version__}")
    sub = parser.add_subparsers(dest="comando", required=True)

    p = sub.add_parser("init", help="Crea la constitución y el estado del proyecto")
    p.add_argument("ruta", nargs="?", default=".")
    p.add_argument("--nombre", default=None)
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("spec", help="Nueva especificación (qué y por qué)")
    p.add_argument("titulo")
    p.add_argument("--ruta", default=".")
    p.set_defaults(func=cmd_spec)

    for nombre, func, ayuda in (
        ("plan", cmd_plan, "Genera el plan técnico de la especificación activa"),
        ("tasks", cmd_tasks, "Genera la lista de tareas ordenadas"),
        ("verify", cmd_verify, "Genera la verificación y revisa que no falte nada"),
        ("status", cmd_status, "Muestra el estado del proyecto"),
    ):
        p = sub.add_parser(nombre, help=ayuda)
        p.add_argument("--ruta", default=".")
        p.set_defaults(func=func)
    return parser


def main(argv=None):
    args = construir_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
