from unittest import TestCase
from main import Solution


class TestSolution(TestCase):

    def test_1(self):
        input = [0, -1, 5]
        expected = 5

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_2(self):
        input = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        expected = 6

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_3(self):
        input = [1]
        expected = 1

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_4(self):
        input = [5,4,-1,7,8]
        expected = 23

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_5(self):
        input = [1, -2]
        expected = 1

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_6(self):
        input = [-11, -2 , -5, -1]
        expected = -1

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_7(self):
        input = [-2, 1, -3, 4]
        expected = 4

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_8(self):
        input = [-2, 1, -3, 4, -1]
        expected = 4

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_9(self):
        input = [-2, 1, -3, 4, -1, 2]
        expected = 5

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_10(self):
        input = [-2, 1, -3, 4, -1, 2, 1]
        expected = 6

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)

    def test_11(self):
        input = [-84,-87,-78,-16,-94,-36,-87,-93,-50,-22,-63,-28,-91,-60,-64,-27,-41,-27,-73,-37,-12,-69,-68,-30,-83,-31,-63,-24,-68,-36,-30,-3,-23,-59,-70,-68,-94,-57,-12,-43,-30,-74,-22,-20,-85,-38,-99,-25,-16,-71,-14,-27,-92,-81,-57,-74,-63,-71,-97,-82,-6,-26,-85,-28,-37,-6,-47,-30,-14,-58,-25,-96,-83,-46,-15,-68,-35,-65,-44,-51,-88,-9,-77,-79,-89,-85,-4,-52,-55,-100,-33,-61,-77,-69,-40,-13,-27,-87,-95,-40]
        expected = -3

        result = Solution().maxSubArray(input)

        self.assertEqual(expected, result)
