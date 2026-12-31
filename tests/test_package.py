import ast
from pathlib import Path
import unittest
import xml.etree.ElementTree as ET

PACKAGE = (Path(__file__).resolve().parents[1] / "ros2_ws" / "src"
           / "learning_nodes")


class PackageTests(unittest.TestCase):
    def test_ros_package(self):
        xml = ET.parse(PACKAGE / "package.xml").getroot()
        self.assertEqual(xml.findtext("name"), "learning_nodes")
        self.assertEqual(xml.findtext("export/build_type"), "ament_python")
        self.assertTrue((PACKAGE / "resource" / "learning_nodes").is_file())
        modules = ["talker", "listener", "figure_eight", "path_publisher"]
        setup = (PACKAGE / "setup.py").read_text(encoding="utf-8")
        for name in modules:
            self.assertIn(f"{name} = learning_nodes.{name}:main", setup)
            source = ast.parse((PACKAGE / "learning_nodes" / (name + ".py")).read_text())
            self.assertTrue(any(isinstance(n, ast.FunctionDef) and n.name == "main"
                                for n in source.body))

    def test_python_syntax(self):
        for file in PACKAGE.rglob("*.py"):
            ast.parse(file.read_text(encoding="utf-8"), filename=str(file))
