**More Clarity at :** https://siddhubn.github.io/TedxAtriaIT-v1.0/

# TEDxAtriaIT Ticketing Demo

A Django prototype for reserving event seats and issuing QR tickets. Attendees select an available seat, go through simulated checkout, and view a ticket. A custom admin panel manages seats and cancellations. The app uses Django templates, SQLite, and qrcode with Pillow.

## Run locally

With Python 3.10–3.13, create a fresh environment instead of reusing the checked-in one:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install 'Django>=5.1,<5.2' 'qrcode[pil]'
cd tedxatria
```

Create an untracked `tedxatria/local_settings.py` in the inner settings package so the demo uses a fresh database and serves its generated QR files:

```python
from .settings import *

DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "local.sqlite3"}}
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "local_media"
```

```sh
python manage.py migrate --settings=tedxatria.local_settings
python manage.py shell --settings=tedxatria.local_settings -c 'from seatselect.models import Seat; Seat.create_seats()'
python manage.py createsuperuser --settings=tedxatria.local_settings
python manage.py runserver --settings=tedxatria.local_settings
```

Open [the booking page](http://127.0.0.1:8000/ticketbook/) or [the admin login](http://127.0.0.1:8000/admin/login/). Checkout does not charge a payment method. Confirmation emails print to the server console. Use fictional attendees for demos.
