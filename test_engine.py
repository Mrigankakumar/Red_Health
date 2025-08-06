
import unittest
from engine import DiscountAllocator
import json

class TestAllocator(unittest.TestCase):
    def setUp(self):
        self.config = {
            "weights": {
                "performanceScore": 0.4,
                "seniorityMonths": 0.2,
                "targetAchievedPercent": 0.3,
                "activeClients": 0.1
            },
            "min": 100,
            "max": 5000
        }
        self.allocator = DiscountAllocator(self.config)

    def test_normal_case(self):
        agents = [
            {"id": "A1", "performanceScore": 90, "seniorityMonths": 18, "targetAchievedPercent": 85, "activeClients": 12},
            {"id": "A2", "performanceScore": 70, "seniorityMonths": 6, "targetAchievedPercent": 60, "activeClients": 8},
        ]
        output = self.allocator.allocate(10000, agents)
        self.assertEqual(len(output), 2)

    def test_equal_agents(self):
        agents = [
            {"id": "A1", "performanceScore": 80, "seniorityMonths": 12, "targetAchievedPercent": 80, "activeClients": 10},
            {"id": "A2", "performanceScore": 80, "seniorityMonths": 12, "targetAchievedPercent": 80, "activeClients": 10},
        ]
        output = self.allocator.allocate(10000, agents)
        self.assertEqual(output[0]["assignedDiscount"], output[1]["assignedDiscount"])

    def test_rounding(self):
        agents = [
            {"id": "A1", "performanceScore": 81, "seniorityMonths": 12, "targetAchievedPercent": 81, "activeClients": 11},
            {"id": "A2", "performanceScore": 79, "seniorityMonths": 12, "targetAchievedPercent": 79, "activeClients": 9},
        ]
        output = self.allocator.allocate(10001, agents)
        total = sum([a["assignedDiscount"] for a in output])
        self.assertLessEqual(total, 10001)

if __name__ == "__main__":
    unittest.main()

