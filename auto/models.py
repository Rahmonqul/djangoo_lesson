from django.db import models

class Author(models.Model):
    full_name= models.CharField(name='F I O', max_length=100, null=True, blank=True)
    full_name2= models.CharField( max_length=100, null=True, blank=True)
    email = models.EmailField(null=True, blank=True, default='')
    age = models.IntegerField()
    passport_number = models.CharField('Pasport raqam', max_length=100)

    class Meta:
        verbose_name = 'Muallif'
        verbose_name_plural = 'Mualliflar'
        ordering = ['F I O']

    def __str__(self):
       return 'malumot '+self.passport_number

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    class Meta:
        verbose_name = 'Kitob'
        verbose_name_plural = 'Kitoblar'

    def __str__(self):
        return self.title
