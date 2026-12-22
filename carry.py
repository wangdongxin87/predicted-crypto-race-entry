"""Steady carry sizing for the predicted crypto paper race.

The race rewards a positive modified profit metric with a gamma
penalty on drawdown, so the book stays small, diversified and
boring on purpose: three liquid majors, equal notional slices,
no leverage, no chasing momentum after a spike.
"""

ASSETS = ("BTC", "ETH", "SOL")
SLICE_USD = 250
MAX_GROSS_USD = 3000


def planned_orders():
    orders = []
    for asset in ASSETS:
        orders.append({"asset": asset, "side": "buy", "usd": SLICE_USD})
    return orders


def gross_exposure(orders):
    return sum(abs(order["usd"]) for order in orders)


def within_budget(orders):
    return gross_exposure(orders) <= MAX_GROSS_USD


def risk_note():
    return (
        "small equal slices keep the drawdown penalty low; "
        "the book earns by staying alive, not by swinging"
    )


def describe():
    lines = []
    for order in planned_orders():
        lines.append(
            f"{order['side']} {order['asset']} ${order['usd']} paper"
        )
    return lines
