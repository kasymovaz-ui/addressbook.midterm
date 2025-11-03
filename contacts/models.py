from django.db import models
from django.core.validators import RegexValidator

class Contact(models.Model):
    last_name = models.CharField("Фамилия", max_length=100)
    first_name = models.CharField("Имя", max_length=100)
    middle_name = models.CharField("Отчество", max_length=100, blank=True, null=True)
    phone = models.CharField(
        "Телефон",
        max_length=16,
        validators=[RegexValidator(r'^\+?\d{7,15}$', 'Некорректный номер')]
    )
    email = models.EmailField("E-mail")
    photo = models.ImageField("Фото", upload_to='photos/', blank=True, null=True)
    birth_date = models.DateField("Дата рождения")

    def __str__(self):
        return f"{self.last_name} {self.first_name}"

    class Meta:
        verbose_name = "Контакт"
        verbose_name_plural = "Контакты"