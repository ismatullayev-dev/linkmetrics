# LinkMetrics V2.0

Ismatullayev Kamronbek uchun sun’iy intellekt yordamida tayyorlangan o‘quv loyihasi.

## Loyiha haqida

Havolalarni qisqartirish, maxsus nom belgilash va kunlik bosishlar statistikasini yig‘ish.

## Ishga tushirish

Python 3.10+.

```bash
pip install -r requirements.txt
uvicorn api_v2:app --reload
```

## Foydalanish
POST /links, GET /r/{alias}, GET /links/{alias}/stats. Ommaviy serverga chiqarishdan oldin himoya qo‘shish kerak.

## Fayllar tuzilishi
link_validation.py — havolalarni tekshirish; link_storage.py — baza; link_service.py — qisqa nomlar; api_v2.py — API.

## Sinov
```bash
python -m unittest discover -v
```

Avvalgi versiya fayllari saqlangan.
