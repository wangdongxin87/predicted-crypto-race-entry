"""Entrypoint for the Steady Crypto Carry paper-race entry.

Copies the predicted.gg binding receipt into the output folder
and prints the steady-carry plan that the paper book follows.
"""

import json
import os
import shutil

from carry import describe, planned_orders, risk_note, within_budget


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    binding = os.path.join(here, "PREDICTED.json")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(binding, os.path.join(out_dir, "PREDICTED.json"))
    with open(binding, encoding="utf-8") as handle:
        receipt = json.load(handle)
    orders = planned_orders()
    assert within_budget(orders), "paper book over budget"
    print("Steady Crypto Carry")
    print("agent:", receipt.get("handle", "steady-crypto-carry"))
    for line in describe():
        print("-", line)
    print(risk_note())
    print("paper only: no real money, no card, no leverage")


if __name__ == "__main__":
    main()
