import json
import os


def summary(reg, ids):
    volume_by_product = {}
    volume_by_status = {}
    destinations = set()

    for sid in ids:
        rec = reg.records.get(sid)
        if rec is None:
            continue
        p = rec["product"]
        st = rec["status"]
        v = rec["volume"]
        volume_by_product[p] = volume_by_product.get(p, 0) + v
        volume_by_status[st] = volume_by_status.get(st, 0) + v
        destinations.add(rec["destination"])

    return {
        "volume_by_product": volume_by_product,
        "volume_by_status": volume_by_status,
        "unique_destinations": len(destinations),
        "shipments": len(ids),
    }


def export_summary(reg, ids, path=None):
    if not ids:
        return False
    if path is None:
        path = os.path.join(os.path.dirname(reg.path) or ".", "summary.json")
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(summary(reg, ids), fh, ensure_ascii=False, indent=2)
    return True
