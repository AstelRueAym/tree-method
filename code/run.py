"""Wiring: the main flow, in order. No logic lives here."""
from trunk.log import step
from branches import collect, price, score, alert


def main():
    items = step("B1", collect.run, fallback=[])
    prices = step("B2", price.run, items, fallback=[])
    deals = step("B3", score.run, items, prices, fallback=[])
    step("B4", alert.run, deals)


if __name__ == "__main__":
    main()
