from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


# models.py
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey("Author", on_delete=models.CASCADE)
    published = models.DateField()
    cover = models.ImageField(upload_to="covers/")
    categories = models.ManyToManyField("Category")
    description = models.TextField(blank=True, null=True)  # <-- long story here


    def __str__(self):
        return self.title




