import argparse

from models import DICTS, add_reference, make_shipment
from storage import Registry
from search import multi
from sorting import sort_by_keys
from report import summary, export_summary


def ask(prompt):
    return input(prompt).strip()


def cmd_add(reg):
    try:
        rec = make_shipment(
            reg.next_id(),
            ask("Дата (YYYY-MM-DD): "),
            ask("Продукт: "),
            float(ask("Объём: ")),
            ask("Пункт назначения: "),
            ask("Транспорт: "),
            ask("Статус: "),
        )
    except (ValueError, KeyError) as exc:
        print(f"ошибка: {exc}")
        return
    reg.add(rec)
    print(f"добавлено id={rec['id']}")


def cmd_delete(reg):
    try:
        sid = int(ask("ID записи: "))
    except ValueError:
        print("ID - целое число")
        return
    print("удалено" if reg.delete(sid) else "запись не найдена")


def cmd_list_all(reg):
    ids = sort_by_keys(reg, reg.all_ids(), "date")
    for sid in ids:
        print(reg.records[sid])


def cmd_search(reg):
    product = ask("Продукт (Enter — не учитывать): ") or None
    destination = ask("Пункт назначения (подстрока): ") or None
    status = ask("Статус (Enter — не учитывать): ") or None
    ids = multi(reg, product=product, destination=destination, status=status)
    print("записей:", len(ids), sorted(ids))


def cmd_summary(reg):
    print(summary(reg, reg.all_ids()))


def cmd_add_ref(reg=None):
    name = ask("Справочник (products/statuses/transports): ")
    if name not in DICTS:
        print("нет такого справочника")
        return
    value = ask("Значение: ")
    try:
        ok = add_reference(name, value)
    except KeyError as exc:
        print(f"ошибка: {exc}")
        return
    print("добавлено" if ok else "уже есть")


def cmd_remove_ref(reg):
    name = ask("Справочник (products/statuses/transports): ")
    if name not in DICTS:
        print("нет такого справочника")
        return
    value = ask("Значение: ")
    try:
        ok, reason = reg.remove_reference(name, value)
    except KeyError as exc:
        print(f"ошибка: {exc}")
        return
    print("удалено" if ok else f"отказ: {reason}")


def cmd_edit(reg):
    try:
        sid = int(ask("ID записи: "))
    except ValueError:
        print("ID - целое число")
        return
    rec = reg.get(sid)
    if rec is None:
        print("запись не найдена")
        return
    fields = {}
    fields["date"] = ask(f"Дата [ {rec['date']} ]: ") or rec["date"]
    fields["product"] = ask(f"Продукт [ {rec['product']} ]: ") or rec["product"]
    vol = ask(f"Объём [ {rec['volume']} ]: ") or str(rec["volume"])
    fields["volume"] = float(vol)
    fields["destination"] = ask(f"Пункт назначения [ {rec['destination']} ]: ") or rec["destination"]
    fields["transport"] = ask(f"Транспорт [ {rec['transport']} ]: ") or rec["transport"]
    fields["status"] = ask(f"Статус [ {rec['status']} ]: ") or rec["status"]
    try:
        new_rec = make_shipment(sid, fields["date"], fields["product"],
                                fields["volume"], fields["destination"],
                                fields["transport"], fields["status"])
    except (ValueError, KeyError) as exc:
        print(f"ошибка: {exc}")
        return
    reg.edit(sid, **{k: v for k, v in new_rec.items() if k != "id"})
    print("запись обновлена")


def cmd_export(reg):
    ids = reg.all_ids()
    if not ids:
        print("реестр пуст — экспорт отклонён")
        return
    if export_summary(reg, ids):
        print("сводка записана в summary.json")
    else:
        print("не удалось записать сводку")


def seed_demo(reg):
    if reg.records:
        return
    demo = [
        ("2026-10-05", "АИ-92", 2400, "НПЗ Омск", "жд", "доставлено"),
        ("2026-11-02", "ДТ", 5100, "Станция Войновка", "жд", "в пути"),
        ("2026-11-18", "АИ-95", 1800, "НПЗ Омск", "авто", "погрузка"),
        ("2026-11-20", "мазут М-100", 7300, "Порт Приморск", "вода", "план"),
        ("2026-11-25", "СУГ", 900, "ГНС Челябинск", "авто", "план"),
    ]
    for date, product, volume, dest, transport, status in demo:
        reg.add(make_shipment(reg.next_id(), date, product, volume, dest, transport, status))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    reg = Registry("shipments.json")
    if args.demo:
        seed_demo(reg)

    menu = [
        ("1", "Добавить отгрузку", cmd_add),
        ("2", "Удалить отгрузку", cmd_delete),
        ("3", "Список отгрузок", cmd_list_all),
        ("4", "Поиск", cmd_search),
        ("6", "Сводка", cmd_summary),
        ("7", "Добавить в справочник", cmd_add_ref),
        ("8", "Удалить из справочника", cmd_remove_ref),
        ("9", "Редактировать запись", cmd_edit),
        ("0", "Экспорт сводки (summary.json)", cmd_export),
        ("q", "Выход", None),
    ]

    while True:
        print("\nМеню:")
        for key, title, _ in menu:
            print(f"{key} — {title}")
        choice = input("Выбор: ").strip()
        if choice == "q":
            break
        for key, _, fn in menu:
            if key == choice:
                if fn is None:
                    return
                if fn is cmd_add_ref:
                    fn()
                else:
                    fn(reg)
                break
        else:
            print("нет такого пункта")


if __name__ == "__main__":
    main()
