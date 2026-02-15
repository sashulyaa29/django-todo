from django.db import models

# Create your models here.
class Task(models.Model):
	task = models.CharField(max_length=250, verbose_name="Задача")
	is_completed = models.BooleanField(default=False, verbose_name="Выполнено")
	created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
	updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

	class Meta:
		verbose_name = "Задача"
		verbose_name_plural = "Задачи"

	def __str__(self):
		return self.task