def by_product(reg, value):
    return set(reg.by_product.get(value, ()))


def by_status(reg, value):
    return set(reg.by_status.get(value, ()))


def by_destination_exact(reg, value):
    return set(reg.by_destination.get(value, ()))


def by_destination(reg, value):
    needle = value.strip()
    if not needle:
        return set()
    return {sid for sid, rec in reg.records.items()
            if needle in rec["destination"]}


def multi(reg, *, product=None, destination=None, status=None,
          date_from=None, date_to=None):
    sets = []
    if product:
        sets.append(by_product(reg, product))
    if destination:
        sets.append(by_destination(reg, destination))
    if status:
        sets.append(by_status(reg, status))
    if date_from:
        sets.append({sid for sid, r in reg.records.items()
                     if r["date"] >= date_from})
    if date_to:
        sets.append({sid for sid, r in reg.records.items()
                     if r["date"] <= date_to})
    if not sets:
        return set()
    result = sets[0].copy()
    for s in sets[1:]:
        result &= s
    return result
