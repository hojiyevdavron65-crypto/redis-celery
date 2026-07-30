import time
from .tasks import ovqat_tayyorlash

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render

from .models import Hayvon

# Boshlang'ich hayvonlar
BOSHLANGICH = [
    {"ism": "Sherzod", "emoji": "🦁", "ovqat": "Go'sht"},
    {"ism": "Malika", "emoji": "🐘", "ovqat": "Pichan"},
    {"ism": "Maymuncha", "emoji": "🐒", "ovqat": "Banan"},
    {"ism": "Asal", "emoji": "🐻", "ovqat": "Baliq"},
]


def bosh_sahifa(request):
    # Baza bo'sh bo'lsa, hayvonlarni yaratamiz
    if not Hayvon.objects.exists():
        for h in BOSHLANGICH:
            Hayvon.objects.create(**h)

    return render(request, "zoo/index.html", {"hayvonlar": Hayvon.objects.all()})


def tez_ovqat(request, hayvon_id):
    boshlandi = time.time()

    hayvon = get_object_or_404(Hayvon, id=hayvon_id)
    hayvon.holat = "tayyorlanmoqda"
    hayvon.save()

    ovqat_tayyorlash.delay(hayvon.id)      # ← .delay() BOR

    return JsonResponse({
        "usul": "✅ Celery bilan",
        "ketgan_vaqt": round(time.time() - boshlandi, 3),
        "izoh": f"{hayvon.ism} uchun ovqat buyurildi. Oshpaz tayyorlayapti 🍳",
    })

def sekin_ovqat(request, hayvon_id):
    boshlandi = time.time()

    hayvon = get_object_or_404(Hayvon, id=hayvon_id)
    hayvon.holat = "tayyorlanmoqda"
    hayvon.save()

    ovqat_tayyorlash.delay(hayvon.id)            # ← .delay() YO'Q

    return JsonResponse({
        "usul": "❌ Celery'siz",
        "ketgan_vaqt": round(time.time() - boshlandi, 2),
        "izoh": f"{hayvon.ism} to'ydi, lekin siz 5 soniya kutdingiz 😬",
    })


def hayvonlar_holati(request):
    return JsonResponse({
        "hayvonlar": [
            {"id": h.id, "holat": h.holat, "holat_matni": h.get_holat_display()}
            for h in Hayvon.objects.all()
        ]
    })