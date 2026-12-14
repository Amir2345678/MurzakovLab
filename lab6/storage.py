import json

from models import DICTS, remove_reference as models_remove_reference


class Registry:
    def __init__(self, path):
        self.path = path
        self.records = {}
        self.by_product = {}
        self.by_destination = {}
        self.by_status = {}
        self.load()

    def load(self):
        try:
            with open(self.path, "r", encoding="utf-8") as fh:
                raw = json.load(fh)
        except FileNotFoundError:
            return
        items = raw.get("records", raw) if isinstance(raw, dict) else raw
        for rec in items:
            rec["id"] = int(rec["id"])
            self.records[rec["id"]] = rec
        self._rebuild_indexes()

    def save(self):
        with open(self.path, "w", encoding="utf-8") as fh:
            json.dump({"records": list(self.records.values())},
                      fh, ensure_ascii=False, indent=2)

    def _rebuild_indexes(self):
        self.by_product.clear()
        self.by_destination.clear()
        self.by_status.clear()
        for rec in self.records.values():
            self._index_add(rec)

    def _index_add(self, rec):
        self.by_product.setdefault(rec["product"], set()).add(rec["id"])
        self.by_destination.setdefault(rec["destination"], set()).add(rec["id"])
        self.by_status.setdefault(rec["status"], set()).add(rec["id"])

    def _index_remove(self, rec):
        for idx, val in (
            (self.by_product, rec["product"]),
            (self.by_destination, rec["destination"]),
            (self.by_status, rec["status"]),
        ):
            ids = idx.get(val)
            if ids is not None:
                ids.discard(rec["id"])
                if not ids:
                    del idx[val]

    def all_ids(self):
        return set(self.records.keys())

    def next_id(self):
        return max(self.records, default=0) + 1

    def get(self, shipment_id):
        return self.records.get(shipment_id)

    def add(self, rec):
        self.records[rec["id"]] = rec
        self._index_add(rec)
        self.save()

    def delete(self, shipment_id):
        rec = self.records.pop(shipment_id, None)
        if rec is None:
            return False
        self._index_remove(rec)
        self.save()
        return True

    def remove_reference(self, name, value):
        if name not in DICTS:
            raise KeyError(f"нет такого справочника: {name!r}")
        used = []
        if name == "products":
            ids = self.by_product.get(value, set())
            if ids:
                used.append(f"by_product: {len(ids)} записей")
        elif name == "statuses":
            ids = self.by_status.get(value, set())
            if ids:
                used.append(f"by_status: {len(ids)} записей")
        elif name == "transports":
            count = sum(1 for r in self.records.values() if r["transport"] == value)
            if count:
                used.append(f"records: {count} записей (индекса нет)")
        if used:
            return False, "значение используется — " + "; ".join(used)
        ok = models_remove_reference(name, value)
        return ok, "" if ok else "значения нет в справочнике"

    def edit(self, shipment_id, **fields):
        rec = self.records.get(shipment_id)
        if rec is None or not fields:
            return rec is not None
        self._index_remove(rec)
        for k, v in fields.items():
            rec[k] = v
        self._index_add(rec)
        self.save()
        return True
