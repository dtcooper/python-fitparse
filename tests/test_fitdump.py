import importlib.util
import pathlib
import unittest
import xml.etree.ElementTree as ElementTree
from importlib.machinery import SourceFileLoader


FITDUMP_PATH = pathlib.Path(__file__).parents[1] / "scripts" / "fitdump"
FITDUMP_SPEC = importlib.util.spec_from_loader("fitdump", SourceFileLoader("fitdump", str(FITDUMP_PATH)))
fitdump = importlib.util.module_from_spec(FITDUMP_SPEC)
FITDUMP_SPEC.loader.exec_module(fitdump)


class GenerateGpxTestCase(unittest.TestCase):
    def test_filename_is_escaped_as_xml_text(self):
        filename = "morning & <afternoon>.fit"

        document = "".join(fitdump.generate_gpx([], filename))
        root = ElementTree.fromstring(document)
        namespace = {"gpx": "http://www.topografix.com/GPX/1/1"}

        self.assertEqual(root.findtext("gpx:metadata/gpx:src", namespaces=namespace), filename)
        self.assertEqual(root.findtext("gpx:trk/gpx:name", namespaces=namespace), filename)


if __name__ == "__main__":
    unittest.main()
