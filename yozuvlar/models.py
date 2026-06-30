from django.db import models

from django.db import models


class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField()
    birth_date = models.DateField()

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=200)
    text = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    mood_time = models.TimeField()
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE
    )

    class Meta:
        ordering = ["-created_date"]

    def __str__(self):
        return self.title