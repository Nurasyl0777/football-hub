from django.db import models
from django.urls import reverse
from django.utils import timezone


class Category(models.Model):
    name = models.CharField('Атауы', max_length=120, unique=True)
    slug = models.SlugField('Slug', max_length=140, unique=True, allow_unicode=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'Санат'
        verbose_name_plural = 'Санаттар'

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField('Тақырып', max_length=220)
    slug = models.SlugField('Slug', max_length=240, unique=True, allow_unicode=True)
    content = models.TextField('Мазмұны')
    author = models.CharField('Автор', max_length=120)
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='news', verbose_name='Санат')
    image = models.ImageField('Сурет', upload_to='news/%Y/%m/', blank=True, null=True)
    published_at = models.DateTimeField('Жарияланған күні', null=True, blank=True)
    is_published = models.BooleanField('Жарияланды', default=False)
    created_at = models.DateTimeField('Құрылған күні', auto_now_add=True)
    updated_at = models.DateTimeField('Жаңартылған күні', auto_now=True)

    class Meta:
        ordering = ['-published_at', '-created_at']
        verbose_name = 'Новость'
        verbose_name_plural = 'Новости'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('news:detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):
        if self.is_published and self.published_at is None:
            self.published_at = timezone.now()
        super().save(*args, **kwargs)
