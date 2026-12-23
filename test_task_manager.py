import unittest
from task_manager import add_task, complete_task, delete_task, tasks

class TestTaskManager(unittest.TestCase):
    def setUp(self):
        tasks.clear()

    def test_add_task(self):
        task = add_task("Learn GitHub")
        self.assertEqual(task["title"], "Learn GitHub")

    def test_complete_task(self):
        task = add_task("Write code")
        self.assertTrue(complete_task(task["id"]))

    def test_delete_task(self):
        task = add_task("Delete me")
        self.assertTrue(delete_task(task["id"]))
        self.assertEqual(len(tasks), 0)

if __name__ == "__main__":
    unittest.main()
  
