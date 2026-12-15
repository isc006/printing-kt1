"""Расчёт стоимости печати. Мамин Марат Сулейманович, группа 3П3.24."""

import argparse
import json
from pathlib import Path

CATALOG = Path(__file__).with_name("price-list.json")


def main():
    prices = json.loads(CATALOG.read_text(encoding="utf-8"))["prices_kopecks"]
    parser = argparse.ArgumentParser(description="Рассчитать стоимость тиража")
    parser.add_argument("product", choices=sorted(prices))
    parser.add_argument("paper", choices=sorted({paper for rates in prices.values() for paper in rates}))
    parser.add_argument("copies", type=int)
    args = parser.parse_args()
    if args.copies <= 0:
        parser.error("тираж должен быть положительным")

    price = prices[args.product].get(args.paper)
    if price is None:
        parser.error("эта бумага недоступна для выбранного изделия")

    rubles, kopecks = divmod(price * args.copies, 100)
    print(f"Тираж: {args.copies} экз. Стоимость: {rubles},{kopecks:02} руб.")


if __name__ == "__main__":
    main()
