from django.db import models


class Hayvon(models.Model):
    HOLATLAR = [
        ("och", "Och"),
        ("tayyorlanmoqda", "Ovqat tayyorlanmoqda"),
        ("toq", "To'q"),
    ]

    ism = models.CharField("Ismi", max_length=50)
    emoji = models.CharField("Rasmi", max_length=10)
    ovqat = models.CharField("Ovqati", max_length=50)

    holat = models.CharField(max_length=20, choices=HOLATLAR, default="och")
    oxirgi_ovqat = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.emoji}{self.ism}"