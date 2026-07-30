import time

from celery import shared_task
from django.utils import timezone

from .models import Hayvon


@shared_task
def ovqat_tayyorlash(hayvon_id):
    hayvon = Hayvon.objects.get(id=hayvon_id)

    print(f"🍳{hayvon.ism} uchun{hayvon.ovqat} tayyorlanmoqda...")
    time.sleep(5)                        # ← oshpaz ishlayapti

    hayvon.holat = "toq"
    hayvon.oxirgi_ovqat = timezone.now()
    hayvon.save()

    print(f"✅{hayvon.ism}{hayvon.ovqat}ni yedi!")

    return f"{hayvon.ism} to'ydi"