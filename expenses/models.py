from django.db import models

class Expense(models.Model):
    amount = models.FloatField()
    category = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)
