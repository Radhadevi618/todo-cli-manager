import unittest
from unittest.mock import patch
import todo


class TestTodoApp(unittest.TestCase):

    def setUp(self):
        todo.tasks.clear()

    def test_add_task(self):
        with patch("builtins.input", return_value="Learn Python"):
            with patch.object(todo, "save_tasks"):
                todo.add_task()

        self.assertEqual(len(todo.tasks), 1)
        self.assertEqual(todo.tasks[0]["task"], "Learn Python")
        self.assertFalse(todo.tasks[0]["completed"])

    def test_mark_completed(self):
        todo.tasks.append({
            "task": "Complete assignment",
            "completed": False
        })

        with patch("builtins.input", return_value="1"):
            with patch.object(todo, "save_tasks"):
                todo.mark_completed()

        self.assertTrue(todo.tasks[0]["completed"])

    def test_delete_task(self):
        todo.tasks.append({
            "task": "Temporary task",
            "completed": False
        })

        with patch("builtins.input", return_value="1"):
            with patch.object(todo, "save_tasks"):
                todo.delete_task()

        self.assertEqual(len(todo.tasks), 0)

    def test_view_empty_tasks(self):
        with patch("builtins.print") as mock_print:
            todo.view_tasks()

        mock_print.assert_called_with("No tasks available.")


if __name__ == "__main__":
    unittest.main()
