from django.db import models


class Workplace(models.Model):
    """Рабочее место сотрудника."""

    name = models.CharField("Название", max_length=100)
    room = models.CharField("Кабинет", max_length=50, blank=True)
    description = models.TextField("Описание", blank=True)

    class Meta:
        verbose_name = "рабочее место"
        verbose_name_plural = "Рабочие места"

    def __str__(self):
        return self.name
