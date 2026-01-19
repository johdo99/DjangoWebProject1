from django.db import models
from django.contrib import admin
from datetime import datetime
from django.urls import reverse
from django.contrib.auth.models import User

# Модель данных Блога (Журнал путешествий)
class Blog(models.Model):
    title = models.CharField(max_length = 100, unique_for_date = "posted", verbose_name = "Название маршрута")
    description = models.TextField(verbose_name = "Краткое описание тура")
    content = models.TextField(verbose_name = "Полный отчет о путешествии")
    posted = models.DateTimeField(default = datetime.now(), db_index = True, verbose_name = "Дата публикации")
    image = models.FileField(default = 'temp.jpg', verbose_name = "Фото пейзажа")

    def get_absolute_url(self):
        return reverse("blogpost", args=[str(self.id)])

    def __str__(self):
        return self.title

    class Meta:
        db_table = "Posts"
        ordering = ["-posted"]
        verbose_name = "статья блога"
        verbose_name_plural = "статьи блога"

admin.site.register(Blog)

# Модель комментариев (Отзывы туристов)
class Comment(models.Model):
    text = models.TextField(verbose_name = "Текст отзыва")
    date = models.DateTimeField(default = datetime.now(), db_index = True, verbose_name = "Дата")
    author = models.ForeignKey(User, on_delete = models.CASCADE, verbose_name = "Турист")
    post = models.ForeignKey(Blog, on_delete = models.CASCADE, verbose_name = "Маршрут")

    def __str__(self):
        return 'Отзыв %s к %s' % (self.author, self.post)

    class Meta:
        db_table = "Comments"
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии к статьям блога"
        ordering = ["-date"]

admin.site.register(Comment)