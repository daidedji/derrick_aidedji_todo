from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=100)
    details = models.TextField(blank=True)
    due_date = models.DateField()
    completed = models.BooleanField(default=False) 
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['due_date', 'title']  # soonest due first
    def __str__(self):
        return f"{self.title} (due {self.due_date})"
