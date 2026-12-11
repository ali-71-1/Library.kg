from django.db import models

class Book(models.Model):
     title = models.CharField(max_length=100, 
                             verbose_name='укажите название книги')

     image_1  = models.ImageField(upload_to='book_images/', 
                                verbose_name='загрузите фото')
     
     image_2 =  models.ImageField(upload_to='book_images/', 
                                verbose_name='загрузите фото')
     
     descripiton = models.TextField(verbose_name='укажите описание книги', null=True)
                                    
     GENRE = (
        ('Фантастика', 'Фантастика'),
        ('Детектив', 'Детектив'),
        ('Роман', 'Роман'),
        ('Научная литература', 'Научная литература'),
    )
     
     genre = models.CharField(max_length=100, choices=GENRE,
                             default='Фантастика', verbose_name='выберите жанр книги')
     
     audio_book = models.URLField(verbose_name='укажите ссылку на аудиокнигу из youtube', null=True,)
     
     author = models.CharField(max_length=100, verbose_name='автор')

     count_pages = models.PositiveIntegerField(verbose_name='количество страниц')

     create_data_book = models.DateField(verbose_name='дата создания книги')

     created_at = models.DateTimeField(auto_now_add=True)

     views = models.PositiveIntegerField(default=0, null=True)

     
     def __str__(self):
         return f'{self.title} - {self.author}'

     class Meta:
         verbose_name = 'книга'
         verbose_name_plural = 'книги' 