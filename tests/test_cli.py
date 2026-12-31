import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from totokit.cli import main, slug  # noqa: E402


class TestSlug(unittest.TestCase):
    def test_acentos_y_espacios(self):
        self.assertEqual(slug("Cobros CoDi para técnicos"), "cobros-codi-para-tecnicos")

    def test_vacio(self):
        self.assertEqual(slug("¡¡¡"), "sin-titulo")


class TestFlujo(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_flujo_completo(self):
        self.assertEqual(main(["init", str(self.raiz), "--nombre", "Demo"]), 0)
        self.assertTrue((self.raiz / "CONSTITUCION.md").exists())
        self.assertIn("Demo", (self.raiz / "CONSTITUCION.md").read_text(encoding="utf-8"))

        self.assertEqual(main(["spec", "Panel de cobros", "--ruta", str(self.raiz)]), 0)
        carpeta = self.raiz / "specs" / "001-panel-de-cobros"
        self.assertTrue((carpeta / "especificacion.md").exists())

        self.assertEqual(main(["plan", "--ruta", str(self.raiz)]), 0)
        self.assertEqual(main(["tasks", "--ruta", str(self.raiz)]), 0)
        self.assertTrue((carpeta / "plan.md").exists())
        self.assertTrue((carpeta / "tareas.md").exists())

        # Con tareas pendientes, verify no da por terminado.
        self.assertEqual(main(["verify", "--ruta", str(self.raiz)]), 1)
        self.assertTrue((carpeta / "verificacion.md").exists())

        tareas = carpeta / "tareas.md"
        tareas.write_text(
            tareas.read_text(encoding="utf-8").replace("- [ ]", "- [x]"),
            encoding="utf-8",
        )
        self.assertEqual(main(["verify", "--ruta", str(self.raiz)]), 0)
        self.assertEqual(main(["status", "--ruta", str(self.raiz)]), 0)

    def test_no_sobrescribe(self):
        main(["init", str(self.raiz), "--nombre", "Demo"])
        ruta = self.raiz / "CONSTITUCION.md"
        ruta.write_text("mi texto", encoding="utf-8")
        main(["init", str(self.raiz), "--nombre", "Demo"])
        self.assertEqual(ruta.read_text(encoding="utf-8"), "mi texto")

    def test_estado_y_contador(self):
        main(["init", str(self.raiz)])
        main(["spec", "Uno", "--ruta", str(self.raiz)])
        main(["spec", "Dos", "--ruta", str(self.raiz)])
        estado = json.loads((self.raiz / ".totokit.json").read_text(encoding="utf-8"))
        self.assertEqual(estado["actual"], "002-dos")
        self.assertTrue((self.raiz / "specs" / "001-uno").is_dir())

    def test_sin_proyecto_falla(self):
        with self.assertRaises(SystemExit):
            main(["spec", "Algo", "--ruta", str(self.raiz)])


if __name__ == "__main__":
    unittest.main()
