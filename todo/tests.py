from django.test import TestCase
from todo.models import Task

class TaskModelTests(TestCase):
    def test_create_task_with_title_only(self):
        """Task should be created with only a title"""
        task = Task.objects.create(title="Buy groceries")
        self.assertEqual(task.title, "Buy groceries")
        self.assertFalse(task.is_completed)
        self.assertIsNotNone(task.date_created)

def test_rename_task_and_add_notes(self):
    """Task title and notes should update correctly"""
    task = Task.objects.create(title="Old Title")
    task.title = "New Title"
    task.notes = "Add Django TDD test coverage"
    task.save()

    updated = Task.objects.get(id=task.id)
    self.assertEqual(updated.title, "New Title")
    self.assertEqual(updated.notes, "Add Django TDD test coverage")

def test_mark_task_complete_and_toggle_back(self):
    """Task completion status should toggle correctly"""
    task = Task.objects.create(title="Finish homework")

    task.is_completed = True
    task.save()
    self.assertTrue(Task.objects.get(id=task.id).is_completed)

    task.is_completed = False
    task.save()
    self.assertFalse(Task.objects.get(id=task.id).is_completed)
