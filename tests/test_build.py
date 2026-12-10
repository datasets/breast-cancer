import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location('build', Path(__file__).parents[1] / 'scripts/main.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ConversionTests(unittest.TestCase):
    def test_cellwise_conversion_preserves_names_and_class_labels(self):
        row = ['40-49','premeno','15-19','0-2','yes','3','right','left_up','no','no-recurrence-events']
        result = module.convert_row(row)
        self.assertEqual(result[1], 'premeno')
        self.assertEqual(result[3], '0-2')
        self.assertEqual(result[4], 'true')
        self.assertEqual(result[8], 'false')
        self.assertEqual(result[9], 'no-recurrence-events')

    def test_missing_values_stay_missing(self):
        row = ['40-49','premeno','15-19','0-2','?','3','right','?','no','recurrence-events']
        converted = module.convert_row(row)
        self.assertEqual(converted[4], '')
        self.assertEqual(converted[7], '')

    def test_unknown_binary_category_is_rejected(self):
        row = ['40-49','premeno','15-19','0-2','not-yes','3','right','left_up','no','recurrence-events']
        with self.assertRaises(ValueError):
            module.convert_row(row)

    def test_frozen_source_preserves_distinct_pattern_edition(self):
        rows = module.build_rows(module.SOURCE.read_text())
        self.assertEqual(len(rows), 272)
        self.assertEqual(len(set(rows)), 272)
        self.assertEqual(set(r[1] for r in rows), {'lt40','ge40','premeno'})
        self.assertEqual(set(r[9] for r in rows), {'no-recurrence-events','recurrence-events'})

if __name__ == '__main__':
    unittest.main()
