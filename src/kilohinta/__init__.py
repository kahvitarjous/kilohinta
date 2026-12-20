"""kilohinta — price-per-kilo (€/kg) helpers for grocery offers.

Normalises pack prices (including bundles) to a comparable €/kg value,
with Finnish decimal-comma parsing. Companion to the free calculator at
https://kahvitarjous.com/kahvin-kilohinta/
"""
from __future__ import annotations

import math
from typing import Iterable, Mapping, Optional

__all__ = ["parse_finnish_number", "price_per_kilo", "format_price_per_kilo", "cheapest_offer"]
__version__ = "1.0.0"


def parse_finnish_number(value) -> Optional[float]:
    """Parse a number written with a Finnish decimal comma, e.g. '9,99' -> 9.99.

    Spaces (including non-breaking thousands separators) are ignored.
    Returns None for unparseable or non-finite input.
    """
    if isinstance(value, (int, float)):
        num = float(value)
        return num if math.isfinite(num) else None
    cleaned = str(value).replace("\u00a0", "").replace(" ", "").replace(",", ".")
    try:
        num = float(cleaned)
    except (TypeError, ValueError):
        return None
    return num if math.isfinite(num) else None


def price_per_kilo(price_eur, weight_grams, pack_count=1) -> Optional[float]:
    """Return the price per kilo in €/kg, or None for invalid input.

    >>> round(price_per_kilo("9,99", 500), 2)
    19.98
    >>> round(price_per_kilo(7.90, 450, pack_count=2), 2)
    8.78
    """
    price = parse_finnish_number(price_eur)
    grams = parse_finnish_number(weight_grams)
    count = parse_finnish_number(pack_count) or 1
    if price is None or grams is None or price <= 0 or grams <= 0 or count <= 0:
        return None
    return (price / (grams * count)) * 1000


def format_price_per_kilo(value) -> Optional[str]:
    """Format a €/kg value in Finnish style, e.g. 19.98 -> '19,98 €/kg'."""
    if value is None:
        return None
    num = parse_finnish_number(value)
    if num is None:
        return None
    return f"{num:.2f}".replace(".", ",") + " €/kg"


def cheapest_offer(offers: Iterable[Mapping]) -> Optional[dict]:
    """Pick the cheapest offer by €/kg.

    Each offer is a mapping with keys price_eur (or priceEur), pack_grams
    (or packGrams) and optional pack_count (or packCount). Returns a copy
    of the winning offer with an added 'price_per_kilo' key, or None.
    """
    best = None
    for offer in offers:
        price = offer.get("price_eur", offer.get("priceEur"))
        grams = offer.get("pack_grams", offer.get("packGrams"))
        count = offer.get("pack_count", offer.get("packCount", 1))
        ppk = price_per_kilo(price, grams, count)
        if ppk is not None and (best is None or ppk < best["price_per_kilo"]):
            best = {**offer, "price_per_kilo": ppk}
    return best
