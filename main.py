# base_gas_calculator.py

"""
Simple script to estimate transaction cost on Base Network.
Author: (your GitHub username)
Date: (today's date)
"""

def estimate_base_gas(gas_price_gwei: float, gas_used: int, eth_price_usd: float) -> float:
    """
    Estimate gas cost in USD on Base Network.

    Args:
        gas_price_gwei: current gas price (in Gwei)
        gas_used: estimated gas usage per transaction
        eth_price_usd: ETH price in USD

    Returns:
        Estimated cost in USD
    """
    # Convert Gwei to ETH
    gas_price_eth = gas_price_gwei / 1e9
    total_gas_eth = gas_price_eth * gas_used
    total_usd = total_gas_eth * eth_price_usd
    return round(total_usd, 6)


if __name__ == "__main__":
    gas_price_gwei = 0.3      # typical on Base
    gas_used = 21000          # simple transfer
    eth_price_usd = 3400      # current price

    cost = estimate_base_gas(gas_price_gwei, gas_used, eth_price_usd)
    print(f"Estimated transaction cost on Base: ${cost}")

# sample.py
def greet(name):
    print(f"Hello, {name}!")

if __name__ == "__main__":
    greet("Base Guild")
