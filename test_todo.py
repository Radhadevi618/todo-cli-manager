
import unittest
from unittest.mock import patch
import todo


class TestTodoApp(unittest.TestCase):

    def setUp(self):
        todo.tasks.clear()

    # Test adding a task with invalid priority
    def test_default_priority(self):
        with patch(
            "builtins.input",
            side_effect=["Learn Git", "Urgent"]
        ):
            with patch.object(todo, "save_tasks"):
                todo.add_task()

        self.assertEqual(todo.tasks[0]["priority"], "Medium")

    # Test marking a task as completed
    def test_mark_completed(self):
        todo.tasks.append({
            "task": "Complete assignment",
            "completed": False,
            "priority": "Medium"
        })

        with patch("builtins.input", return_value="1"):
            with patch.object(todo, "save_tasks"):
                todo.mark_completed()

        self.assertTrue(todo.tasks[0]["completed"])

    # Test searching for a task
    def test_search_task(self):
        todo.tasks.append({
            "task": "Learn Python",
            "completed": False,
            "priority": "Medium"
        })

        with patch("builtins.input", return_value="python"):
            with patch("builtins.print") as mock_print:
                todo.search_task()

        mock_print.assert_called_with(
            "1. Learn Python - Pending"
        )

    # Test deleting a task
    def test_delete_task(self):
        todo.tasks.append({
            "task": "Temporary task",
            "completed": False,
            "priority": "Low"
        })

        with patch("builtins.input", return_value="1"):
            with patch.object(todo, "save_tasks"):
                todo.delete_task()

        self.assertEqual(len(todo.tasks), 0)

    # Test viewing an empty task list
    def test_view_empty_tasks(self):
        with patch("builtins.print") as mock_print:
            todo.view_tasks()

        mock_print.assert_called_with("No tasks available.")


if __name__ == "__main__":
    unittest.main()
