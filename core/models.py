from django.db import models
from django.conf import settings


class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        db_table = 'categories'

    def __str__(self):
        return self.name

class Note(models.Model):
    title=models.CharField(max_length=100)
    text=models.TextField()
    category=models.ForeignKey(Category,on_delete=models.CASCADE)
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    date_created=models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table='notes'

    def __str__(self):
        return self.title









