import unittest

from fitparse.processors import FitFileDataProcessor


class ProcessorErrorHandlingTestCase(unittest.TestCase):
    def test_processor_attribute_error_is_not_silently_ignored(self):
        class RaisingProcessor(FitFileDataProcessor):
            def process_field_test(self, field_data):
                raise AttributeError("processor failure")

        with self.assertRaisesRegex(AttributeError, "processor failure"):
            RaisingProcessor()._run_processor("process_field_test", object())


if __name__ == "__main__":
    unittest.main()
