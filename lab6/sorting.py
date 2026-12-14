def sort_by_keys(reg, ids, key="id"):
    if isinstance(key, (tuple, list)):
        return sorted(ids, key=lambda sid: tuple(reg.records[sid][k] for k in key) + (sid,))
    return sorted(ids, key=lambda sid: (reg.records[sid][key], sid))


def binary_search(reg, sorted_ids, field, value):
    lo, hi = 0, len(sorted_ids) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        cur = reg.records[sorted_ids[mid]][field]
        if cur == value:
            return sorted_ids[mid]
        if cur < value:
            lo = mid + 1
        else:
            hi = mid - 1
    return None
