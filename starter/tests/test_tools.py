import unittest
from tools import lookup_club_room, ping


class ToolsTest(unittest.TestCase):
    def test_ping(self):
        self.assertEqual(ping(), "pong")

    def test_known_club(self):
        self.assertEqual(lookup_club_room("orbit"), "Б-204")

    def test_unknown_club_is_a_normal_result(self):
        self.assertEqual(lookup_club_room("ORBIT"), "Клуб не найден")
