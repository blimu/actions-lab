"""무료 배송 경계와 지역 추가 요금을 함께 확인한다."""
import unittest

from shipping import calculate_shipping


class ShippingTests(unittest.TestCase):
    def test_below_threshold(self):
        self.assertEqual(calculate_shipping(49999), 3000)

    def test_at_threshold(self):
        self.assertEqual(calculate_shipping(50000), 0)

    def test_remote_below_threshold(self):
        self.assertEqual(calculate_shipping(49999, remote_area=True), 6000)

    def test_remote_at_threshold(self):
        self.assertEqual(calculate_shipping(50000, remote_area=True), 3000)


if __name__ == "__main__":
    unittest.main()
