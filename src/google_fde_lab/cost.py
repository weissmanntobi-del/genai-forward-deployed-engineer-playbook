from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PriceCard:
    input_per_million: float = 0.15
    output_per_million: float = 0.60


def estimate_cost(input_tokens: int, output_tokens: int, price: PriceCard | None = None) -> float:
    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("token counts cannot be negative")
    price = price or PriceCard()
    return (
        input_tokens / 1_000_000 * price.input_per_million
        + output_tokens / 1_000_000 * price.output_per_million
    )
