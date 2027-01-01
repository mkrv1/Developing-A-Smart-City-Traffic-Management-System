"""White-box testing, condition testing.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] isinstance(max_age_minutes, (int, float))
    [b] isinstance(max_age_minutes, bool)
    a=T b=T: test_age_type
    a=T b=F: test_some_outdated
    a=F b=T: impossible, every bool is also an int in Python
    a=F b=F: test_text_age

Condition 2:
    [a] max_age_minutes > 0
    a=T: test_some_outdated
    a=F: test_age_range

Condition 3:
    [a] latest is None
    a=T: test_some_outdated
    a=F: test_some_outdated

Condition 4:
    [a] age.total_seconds() / 60 > max_age_minutes
    a=T: test_some_outdated
    a=F: test_some_outdated
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import flag_outdated_traffic


class FlagOutdatedTrafficConditionTest(unittest.TestCase):

    def test_some_outdated(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Conditions: 1: a=T b=F; 2: a=T; 3: a=F; 3: a=T; 4: a=F; 4: a=T
        data = sample()
        # Expected: ["R3", "R5"]
        # Actual: ["R3", "R5"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, ["R3", "R5"])

    def test_age_type(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Conditions: 1: a=T b=T
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum age must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            flag_outdated_traffic(data, "2026-12-31T12:00:00", True)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_age_range(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Conditions: 2: a=F
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T12:00:00", -0.1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_text_age(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Conditions: 1: a=F b=F
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum age must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            flag_outdated_traffic(data, "2026-12-31T10:00:00", "60")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
