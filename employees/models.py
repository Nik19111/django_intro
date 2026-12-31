from django.db import models


class Employee(models.Model):
    """Сотрудник компании."""

    full_name = models.CharField("ФИО", max_length=150)
    position = models.CharField("Должность", max_length=100)
    workplace = models.ForeignKey(
        "workplaces.Workplace",
        verbose_name="Рабочее место",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )

    class Meta:
        verbose_name = "сотрудник"
        verbose_name_plural = "Сотрудники"

    def __str__(self):
        return self.full_name
