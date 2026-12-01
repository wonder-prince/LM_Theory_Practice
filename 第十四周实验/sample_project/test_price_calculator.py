# 教学说明：本文件用于验证核心流程、边界条件和预期结果。
# 阅读时先确认输入与路径，再观察核心处理和输出；修改后应重新运行对应步骤。

import unittest

from price_calculator import discounted_total


class PriceCalculatorTests(unittest.TestCase):
    def test_ten_percent_discount(self):
        self.assertEqual(discounted_total(100, 2, 0.10), 180.0)

    def test_no_discount(self):
        self.assertEqual(discounted_total(25, 4, 0), 100.0)

    def test_invalid_discount(self):
        with self.assertRaises(ValueError):
            discounted_total(100, 1, 1.5)


if __name__ == "__main__":
    unittest.main()

