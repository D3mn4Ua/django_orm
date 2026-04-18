from django.db import models

class User(models.Model):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "admin"
        USER = "USER", "user"

    name = models.CharField(max_length=255)
    email = models.EmailField()
    role = models.CharField(max_length=10, choices=Role.choices)

    def __str__(self):
        return f"{self.name}, {self.role}"
