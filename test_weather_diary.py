"""
Модульные тесты для Weather Diary
Автор: Мирсаитов Ильдар Ренатович
"""

import unittest
import os
import tempfile
from weather_manager import WeatherRecord, WeatherManager

class TestWeatherRecord(unittest.TestCase):
    def test_record_creation(self):
        record = WeatherRecord("2024-06-15", 22.5, "Солнечно", False)
        self.assertEqual(record.date, "2024-06-15")
        self.assertEqual(record.temperature, 22.5)
    
    def test_record_to_dict(self):
        record = WeatherRecord("2024-06-15", 22.5, "Солнечно", False)
        data = record.to_dict()
        self.assertEqual(data['date'], "2024-06-15")

class TestWeatherManager(unittest.TestCase):
    def setUp(self):
        self.temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
        self.temp_file.close()
        self.manager = WeatherManager(self.temp_file.name)
        self.manager.clear_all_records()
    
    def tearDown(self):
        if os.path.exists(self.temp_file.name):
            os.unlink(self.temp_file.name)
    
    def test_add_record_positive(self):
        success, _ = self.manager.add_record("2024-06-15", 22.5, "Солнечно", False)
        self.assertTrue(success)
    
    def test_add_record_invalid_date(self):
        success, _ = self.manager.add_record("15.06.2024", 22.5, "Солнечно", False)
        self.assertFalse(success)
    
    def test_add_record_empty_description(self):
        success, _ = self.manager.add_record("2024-06-15", 22.5, "", False)
        self.assertFalse(success)
    
    def test_add_record_duplicate(self):
        self.manager.add_record("2024-06-15", 22.5, "Солнечно", False)
        success, _ = self.manager.add_record("2024-06-15", 25.0, "Жарко", False)
        self.assertFalse(success)
    
    def test_filter_by_date(self):
        self.manager.add_record("2024-06-15", 22.5, "Солнечно", False)
        filtered = self.manager.filter_by_date("2024-06-15")
        self.assertEqual(len(filtered), 1)
    
    def test_filter_by_temperature(self):
        self.manager.add_record("2024-06-15", 22.5, "Солнечно", False)
        self.manager.add_record("2024-06-16", 18.0, "Пасмурно", True)
        filtered = self.manager.filter_by_temperature(20.0)
        self.assertEqual(len(filtered), 1)
    
    def test_get_statistics(self):
        self.manager.add_record("2024-06-15", 22.5, "Солнечно", False)
        self.manager.add_record("2024-06-16", 18.0, "Пасмурно", True)
        stats = self.manager.get_statistics()
        self.assertEqual(stats['total'], 2)
        self.assertEqual(stats['rainy_days'], 1)

def run_tests():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    suite.addTests(loader.loadTestsFromTestCase(TestWeatherRecord))
    suite.addTests(loader.loadTestsFromTestCase(TestWeatherManager))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("\n✅ Тесты завершены")
    return result.wasSuccessful()

if __name__ == "__main__":
    run_tests()