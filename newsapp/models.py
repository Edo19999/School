from django.db import models


class Tag(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name = 'Тег'
        verbose_name_plural = 'Теги'
        ordering = ['name']

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()
    image = models.URLField(blank=True)
    published_at = models.DateTimeField()

    # Через таблицу-связку Scope
    tags = models.ManyToManyField(Tag, through='Scope', related_name='articles')

    class Meta:
        verbose_name = 'Статья'
        verbose_name_plural = 'Статьи'
        ordering = ['-published_at']

    def __str__(self):
        return self.title


class Scope(models.Model):
    article = models.ForeignKey(Article, on_delete=models.CASCADE, related_name='scopes')
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE, related_name='scopes')
    is_main = models.BooleanField(default=False)

    class Meta:
        verbose_name = 'Раздел (связка)'
        verbose_name_plural = 'Разделы (связки)'
        # основной тег должен идти первым, затем остальные по алфавиту
        ordering = ['-is_main', 'tag__name']

    def __str__(self):
        return f'{self.article} — {self.tag} ({"главный" if self.is_main else "доп"})'
