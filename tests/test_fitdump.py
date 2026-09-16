import importlib.util
import os
import pathlib
import tempfile
import unittest
from importlib.machinery import SourceFileLoader


FITDUMP_PATH = pathlib.Path(__file__).parents[1] / "scripts" / "fitdump"
FITDUMP_SPEC = importlib.util.spec_from_loader("fitdump", SourceFileLoader("fitdump", str(FITDUMP_PATH)))
fitdump = importlib.util.module_from_spec(FITDUMP_SPEC)
FITDUMP_SPEC.loader.exec_module(fitdump)


class ParseArgsTestCase(unittest.TestCase):
    def test_verbose_gpx_keeps_messages_for_gpx_generator(self):
        input_file = tempfile.NamedTemporaryFile(delete=False)
        input_file.close()
        options = fitdump.parse_args(["-v", "--type", "gpx", input_file.name])
        try:
            self.assertFalse(options.as_dict)
        finally:
            options.infile.close()
            os.unlink(input_file.name)


if __name__ == "__main__":
    unittest.main()
