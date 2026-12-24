"""Convierte el CSV del scraper (Places API) en una ciudad de la web.

Uso: python scripts/csv_to_web.py resultados.csv villa-la-angostura "Villa La Angostura"
"""

import csv
import datetime
import json
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "web" / "data"


def number(value, cast=float):
    return cast(float(value)) if value not in (None, "") else None


def to_place(row):
    phone = (row.get("phone") or "").replace(" ", "").replace("-", "") or None
    return {
        "name": row["name"],
        "type": (row.get("type") or "").replace("_", " ").capitalize(),
        "group": "hotel" if row.get("type") in ("hotel", "hostel") else "casa",
        "rating": number(row.get("rating")),
        "reviews": number(row.get("reviews_count"), int),
        "phone": phone,
        # Solo celulares argentinos en formato internacional; no verifica que usen WhatsApp.
        "whatsapp": f"https://wa.me/{phone[1:]}" if phone and phone.startswith("+549") else None,
        "links": [row["website"]] if row.get("website") else [],
        "portal": None,
        "maps": row.get("google_maps_url") or None,
        "lat": number(row.get("lat")),
        "lon": number(row.get("lng")),
        "neighborhood": None,
        "beach_m": None,
        "bedrooms": None,
        "capacity": None,
        "bathrooms": None,
    }


def main(source, city_id, city_name):
    with open(source, encoding="utf-8-sig", newline="") as handle:
        places = [to_place(row) for row in csv.DictReader(handle)]
    (DATA / f"{city_id}.json").write_text(json.dumps(places, ensure_ascii=False), encoding="utf-8")

    index = DATA / "cities.json"
    cities = [c for c in json.loads(index.read_text(encoding="utf-8")) if c["id"] != city_id]
    cities.append({
        "id": city_id,
        "name": city_name,
        "file": f"data/{city_id}.json",
        "source": "Google Places API",
        "updated": datetime.date.today().strftime("%d/%m/%Y"),
    })
    index.write_text(json.dumps(cities, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(places)} alojamientos en {city_name}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
