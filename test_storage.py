# tests/test_storage.py
import unittest
from storage import Storage


class TestStorage(unittest.TestCase):
 def setUp(self):
  self.s = Storage(max_tasks=3)


def test_add_and_get(self):
 t1 = self.s.add_task('Task one')
