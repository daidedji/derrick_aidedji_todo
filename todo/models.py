from django.db import models

class Task(models.Model):
    title = models.CharField(max_length=255)
    notes = models.TextField(blank=True, null=True)
    due_date = models.DateField(blank=True, null=True)
    priority = models.PositiveIntegerField(default=0)
    is_completed = models.BooleanField(default=False)
    is_daily_five = models.BooleanField(default=False)
    date_created = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ['due_date', 'title']

    def __str__(self):
        due_display = f" (due {self.due_date})" if self.due_date else ""
        return f"{self.title}{due_display}"
