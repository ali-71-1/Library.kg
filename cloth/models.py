from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Buyer(models.Model):
    name = models.CharField(max_length=100, verbose_name='Имя покупателя')

    class Meta:
        verbose_name = 'Покупатель'
        verbose_name_plural = 'Покупатели'

    def __str__(self):
        return self.name


class Cloth(models.Model):
    title = models.CharField(max_length=100, verbose_name='Название вещи')
    price = models.CharField(max_length=50, default='0', verbose_name='Цена')
    created_at = models.DateField(auto_now_add=True, verbose_name='Дата добавления')
    buyers = models.ManyToManyField(
        Buyer,
        blank=True,
        related_name='clothes',
        verbose_name='Покупатели',
    )

    class Meta:
        verbose_name = 'Вещь'
        verbose_name_plural = 'Вещи'

    def __str__(self):
        return self.title


class TagNumber(models.Model):
    cloth = models.ForeignKey(
        Cloth,
        on_delete=models.CASCADE,
        unique=True,
        related_name='tag_numbers',
        verbose_name='Вещь',
    )
    number = models.CharField(max_length=100, unique=True, verbose_name='Номер бирки')

    class Meta:
        verbose_name = 'Номер бирки'
        verbose_name_plural = 'Номера бирок'

    def __str__(self):
        return self.number


class Comment(models.Model):
    cloth = models.ForeignKey(
        Cloth,
        on_delete=models.CASCADE,
        related_name='comments',
        verbose_name='Вещь',
    )
    text = models.TextField(blank=True, verbose_name='Комментарий')
    mark = models.FloatField(
        default=5.0,
        validators=[MinValueValidator(1.0), MaxValueValidator(10.0)],
        verbose_name='Оценка',
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')

    class Meta:
        verbose_name = 'Комментарий'
        verbose_name_plural = 'Комментарии'

    def __str__(self):
        return f'{self.cloth.title} ({self.mark})'