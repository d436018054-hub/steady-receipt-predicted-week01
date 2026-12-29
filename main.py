"""Steady Receipt: conservative prediction-market paper bot.

make.fun bounty: predicted-predictions-week-01 (predicted.gg paper trading).
Entrypoint contract: copy PREDICTED.json to the output directory
(MAKEFUN_OUTPUT_DIR, default /output), byte for byte, and fail loudly if the
bind file is missing. Live trading runs outside the grader sandbox
(env_secrets: false, no network there); this file holds the exact rules the
live runner follows. No API keys are read or stored here.
"""
import json
import os
import shutil

RULES = {
    "asset_class": "prediction",          # purity: prediction contracts only
    "price_band": (0.90, 0.97),           # buy the high-probability side only
    "max_position_frac": 0.002,           # <=0.2% of equity per position
    "max_open_positions": 12,             # diversify across unrelated events
    "daily_loss_stop_frac": 0.01,         # halt new orders after -1% day
    "min_window_fills": 12,               # brief requires >=10
    "order_tag": "mf1.{commit8}.{n}",     # >=80% of accepted orders tagged
    "min_liquidity_usd": 5000,            # only liquid books
    "max_spread": 0.03,                   # skip wide books
    "take_profit": 0.995,                 # exit near resolution value
    "stop_loss_frac": 0.35,               # cut a position down 35%
}


def position_qty(equity: float, price: float) -> float:
    """Contracts to buy so notional stays <= max_position_frac of equity."""
    if price <= 0:
        return 0.0
    return int((equity * RULES["max_position_frac"]) / price)


def acceptable(price: float, liquidity: float, spread: float) -> bool:
    lo, hi = RULES["price_band"]
    return (
        lo <= price <= hi
        and liquidity >= RULES["min_liquidity_usd"]
        and spread <= RULES["max_spread"]
    )


def order_payload(commit8: str, n: int, symbol: str, qty: float,
                  limit_price: float) -> dict:
    return {
        "client_order_id": RULES["order_tag"].format(commit8=commit8, n=n),
        "symbol": symbol,
        "asset_class": "prediction",
        "side": "buy",
        "qty": f"{qty:.2f}",
        "type": "limit",
        "limit_price": f"{limit_price:.2f}",
        "time_in_force": "gtc",
    }


def main() -> None:
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR") or os.path.dirname(
        os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    src = os.path.join(bot_dir, "PREDICTED.json")
    if not os.path.isfile(src):
        raise SystemExit(f"PREDICTED.json missing at {src}; bind step not done")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "PREDICTED.json"))
    print(json.dumps({"strategy": "steady-receipt", "rules": RULES},
                     default=str))


if __name__ == "__main__":
    main()
