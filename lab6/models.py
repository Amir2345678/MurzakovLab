import json

DICT_PATH = "dicts.json"

PRODUCTS = {"АИ-92", "АИ-95", "ДТ", "мазут М-100", "СУГ"}
STATUSES = {"доставлено", "в пути", "погрузка", "план"}
TRANSPORTS = {"жд", "авто", "вода"}

DICTS = {
    "products": PRODUCTS,
    "statuses": STATUSES,
    "transports": TRANSPORTS,
}


def _save_dicts():
    with open(DICT_PATH, "w", encoding="utf-8") as fh:
        json.dump({k: sorted(v) for k, v in DICTS.items()},
                  fh, ensure_ascii=False, indent=2)


def add_reference(name, value):
    if name not in DICTS:
        raise KeyError(f"нет такого справочника: {name!r}")
    if value in DICTS[name]:
        return False
    DICTS[name].add(value)
    _save_dicts()
    return True


def remove_reference(name, value):
    if name not in DICTS:
        raise KeyError(f"нет такого справочника: {name!r}")
    if value not in DICTS[name]:
        return False
    DICTS[name].discard(value)
    _save_dicts()
    return True


def make_shipment(shipment_id, date, product, volume, destination, transport, status):
    if product not in PRODUCTS:
        raise ValueError(f"неизвестный продукт: {product!r}")
    if transport not in TRANSPORTS:
        raise ValueError(f"неизвестный транспорт: {transport!r}")
    if status not in STATUSES:
        raise ValueError(f"неизвестный статус: {status!r}")
    volume = float(volume)
    if not (0 < volume <= 100000):
        raise ValueError("объём должен быть в диапазоне (0; 100000]")
    return {
        "id": int(shipment_id),
        "date": date,
        "product": product,
        "volume": volume,
        "destination": destination,
        "transport": transport,
        "status": status,
    }
