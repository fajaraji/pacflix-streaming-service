# PacFlix – Python demo of streaming plans, upgrades, and referrals

This is a small, beginner-friendly Python script that simulates a video-streaming service with three subscription tiers and a few simple business rules. It uses `tabulate` to print plan benefits in a table.

## Explore the implementation

Run the examples to compare the price for a returning subscriber and a new subscriber with a referral code.

- [Plans, discount rules, and example customers](main.py)

## Plans
- **Basic Plan** – SD, 1 device, 3rd-party movies — **Rp 120.000**
- **Standard Plan** – HD, 2 devices, Sports (F1/Football/Basketball) — **Rp 160.000**
- **Premium Plan** – UHD, 4 devices, PacFlix Originals — **Rp 200.000**

## What the code does
- `User.check_benefit()` — prints the full benefits table.
- `User.check_plan(username)` — looks up the user from the in-memory `data` dict and prints their plan, duration, and a per-plan table.
- `User.upgrade_plan(username, current_plan, new_plan)` — **blocks downgrades**; if subscribed **≥ 12 months**, upgrading applies a **50% discount** (as coded); otherwise full price.
- `NewUser.check_benefit()` — prints the benefits table.
- `NewUser.pick_plan(new_plan, referral_code)` — validates plan; if referral code matches any in `data`, applies a **4% referral discount**; else no discount.

> Notes: prices are in IDR; matching is case/space sensitive; discounts follow the current code (50% loyalty, 4% referral).

## Data shape
`data = { username: [current_plan, duration_in_months, referral_code], ... }`

## Run the examples

```bash
python -m pip install tabulate
python main.py
```

The script prints worked examples using its in-memory records. Edit the sample calls in `main.py` to try other inputs.
