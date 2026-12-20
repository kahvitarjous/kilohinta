# kilohinta

Price-per-kilo (€/kg) helpers for grocery offers: bundle-aware normalisation
and Finnish decimal-comma parsing.

Coffee packs come in many sizes (450 g, 500 g, bundles), so the shelf price
is misleading. `kilohinta` converts every offer to euros per kilo so packs
can be compared honestly — the same method used by the free calculator at
[kahvitarjous.com/kahvin-kilohinta](https://kahvitarjous.com/kahvin-kilohinta/).

## Usage

```python
from kilohinta import price_per_kilo, format_price_per_kilo, cheapest_offer

price_per_kilo("9,99", 500)            # 19.98  (€/kg)
format_price_per_kilo(19.98)           # "19,98 €/kg"

cheapest_offer([
    {"name": "A", "price_eur": "9,99", "pack_grams": 500},
    {"name": "B", "price_eur": 7.90, "pack_grams": 450, "pack_count": 2},
])
# {"name": "B", ..., "price_per_kilo": 8.777...}
```

## Functions

- `parse_finnish_number(value)` — parse `9,99` style numbers; `None` if invalid.
- `price_per_kilo(price_eur, weight_grams, pack_count=1)` — €/kg or `None`.
- `format_price_per_kilo(value)` — Finnish formatting, e.g. `19,98 €/kg`.
- `cheapest_offer(offers)` — winning offer dict with `price_per_kilo` added.

MIT licensed. Maintained by Kahvi Tarjous (support@kahvitarjous.com).
