# Day 71 - 2026-12-16 - Laundry Cost Calculator
# Repo: 2026-12-16-laundry-cost-calculator
# What it does: kapor er ojon (kg) dile ek dhulay koto detergent
# lagbe, pani koto litre lagbe ar mot koto taka khoroch hobe seta
# hisab kore. Mashe koybar dhowa hoy seta dile masher mot khoroch
# o ber kore dey.
# Useful for: bashay kapor dhowa ba laundry dokane dewar age
# khoroch age theke jana, ar detergent kine kotodin cholbe seta
# bojha.
#
# Usage:
#   python3 laundry-cost-calculator.py --weight 5 --price 800
#       -> 5 kg kapor, detergent 800 taka/kg hole khoroch dekhabe
#   python3 laundry-cost-calculator.py --weight 5 --price 800 --washes 12
#       -> mashe 12 bar dhule masher khoroch o dekhabe
#   python3 laundry-cost-calculator.py --test
#   python3 laundry-cost-calculator.py   (interactive)
#
# Note: --dose er default 20 gram/kg ekta starting estimate;
# asol poriman detergent er packet er gaye lekha thake, seta diye
# change kore nile hisab aro sothik hobe. Pani 10 litre/kg o
# ekta anumanik hisab.

import sys


def detergent_needed(weight_kg, dose_g_per_kg=20):
    """Ek dhulay koto gram detergent lagbe."""
    if weight_kg <= 0:
        raise ValueError("kapor er ojon 0 er beshi hote hobe")
    if dose_g_per_kg <= 0:
        raise ValueError("detergent er dose 0 er beshi hote hobe")
    return weight_kg * dose_g_per_kg


def water_needed(weight_kg, litres_per_kg=10):
    """Ek dhulay anumanik koto litre pani lagbe."""
    if weight_kg <= 0:
        raise ValueError("kapor er ojon 0 er beshi hote hobe")
    if litres_per_kg <= 0:
        raise ValueError("pani 0 er beshi hote hobe")
    return weight_kg * litres_per_kg


def wash_cost(weight_kg, detergent_price_per_kg, dose_g_per_kg=20,
              extra_cost=0):
    """Ek dhular mot khoroch (taka): detergent + onno khoroch."""
    if detergent_price_per_kg < 0:
        raise ValueError("detergent er dam negative hote parbe na")
    if extra_cost < 0:
        raise ValueError("onno khoroch negative hote parbe na")
    grams = detergent_needed(weight_kg, dose_g_per_kg)
    detergent_cost = grams / 1000 * detergent_price_per_kg
    return round(detergent_cost + extra_cost, 2)


def monthly_cost(per_wash, washes_per_month):
    """Masher mot khoroch."""
    if washes_per_month < 0:
        raise ValueError("masher dhular sonkha negative hote parbe na")
    return round(per_wash * washes_per_month, 2)


def show(weight_kg, detergent_price_per_kg, dose_g_per_kg=20,
         extra_cost=0, washes_per_month=None):
    grams = detergent_needed(weight_kg, dose_g_per_kg)
    litres = water_needed(weight_kg)
    cost = wash_cost(weight_kg, detergent_price_per_kg,
                     dose_g_per_kg, extra_cost)
    print(f"Kapor: {weight_kg:g} kg")
    print(f"Detergent lagbe: {grams:.0f} gram "
          f"({dose_g_per_kg:g} gram/kg hishebe)")
    print(f"Pani lagbe: motamuti {litres:.0f} litre")
    print(f"Ek dhular khoroch: {cost:.2f} taka")
    if washes_per_month:
        print(f"Mashe {washes_per_month:g} bar dhule mot khoroch: "
              f"{monthly_cost(cost, washes_per_month):.2f} taka")


def run_tests():
    checks = []

    def check(name, got, want):
        ok = got == want
        checks.append(ok)
        print(("PASS " if ok else "FAIL ") + f"{name}: {got} (asha {want})")

    check("5 kg te detergent", detergent_needed(5), 100.0)
    check("5 kg te pani", water_needed(5), 50.0)
    check("5 kg, 800 taka/kg", wash_cost(5, 800), 80.0)
    check("extra 20 taka soho", wash_cost(5, 800, extra_cost=20), 100.0)
    check("mashe 12 bar", monthly_cost(100.0, 12), 1200.0)
    check("2.5 kg te detergent", detergent_needed(2.5), 50.0)
    try:
        detergent_needed(0)
        checks.append(False)
        print("FAIL 0 kg te bhul dhora jayni")
    except ValueError:
        checks.append(True)
        print("PASS 0 kg te bhul dhora geche")
    try:
        wash_cost(5, -100)
        checks.append(False)
        print("FAIL negative dam e bhul dhora jayni")
    except ValueError:
        checks.append(True)
        print("PASS negative dam e bhul dhora geche")
    if all(checks):
        print(f"\nSob test pass ({len(checks)}/{len(checks)})")
        return 0
    print(f"\nKichu test fail: {sum(checks)}/{len(checks)} pass")
    return 1


def interactive():
    print("Laundry Cost Calculator")
    try:
        weight = float(input("Kapor er ojon (kg): "))
        price = float(input("Detergent er dam (taka/kg): "))
        dose_in = input("Detergent dose gram/kg (khali rakhle 20): ").strip()
        dose = float(dose_in) if dose_in else 20
        extra_in = input("Onno khoroch taka (khali rakhle 0): ").strip()
        extra = float(extra_in) if extra_in else 0
        washes_in = input("Mashe koybar dhowa hoy (khali rakhle bad): ").strip()
        washes = float(washes_in) if washes_in else None
    except ValueError:
        print("Sothik sonkha dao.")
        return 1
    try:
        show(weight, price, dose, extra, washes)
    except ValueError as err:
        print(err)
        return 1
    return 0


def main(argv):
    if "--test" in argv:
        return run_tests()
    args = {}
    i = 0
    while i < len(argv):
        if argv[i].startswith("--") and i + 1 < len(argv):
            args[argv[i][2:]] = argv[i + 1]
            i += 2
        else:
            i += 1
    if "weight" in args and "price" in args:
        try:
            show(float(args["weight"]), float(args["price"]),
                 float(args.get("dose", 20)),
                 float(args.get("extra", 0)),
                 float(args["washes"]) if "washes" in args else None)
        except ValueError as err:
            print(err)
            return 1
        return 0
    return interactive()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
