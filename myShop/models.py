from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100, verbose_name='укажите название товара')

    description = models.TextField(verbose_name='укажите описание товара', null=True)

    price = models.IntegerField(verbose_name='укажите цену товара', null=True)

    stock = models.IntegerField(verbose_name='количество на складе', null=True)

    sku = models.CharField(max_length=100, verbose_name='укажите артикул товара')

    is_available = models.BooleanField(default=True, verbose_name='в наличии')

    create_data_product = models.DateField(verbose_name='дата поступления товара', null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} - {self.sku}'

    class Meta:
        verbose_name = 'товар'
        verbose_name_plural = 'товары'


class SerialNumber(models.Model):
    product = models.OneToOneField(
        Product,
        on_delete=models.CASCADE,
        verbose_name='товар',
    )

    number = models.CharField(max_length=100, verbose_name='укажите серийный номер')

    issued_at = models.DateField(verbose_name='дата выдачи', null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.number} - {self.product.name}'

    class Meta:
        verbose_name = 'серийный номер'
        verbose_name_plural = 'серийные номера'


class ProductComment(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        verbose_name='товар',
    )

    author = models.CharField(max_length=100, verbose_name='автор')

    text = models.TextField(verbose_name='текст комментария')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.author} - {self.product.name}'

    class Meta:
        verbose_name = 'комментарий к товару'
        verbose_name_plural = 'комментарии к товарам'