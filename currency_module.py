import requests
import json
from datetime import datetime


class CurrencyConverter:
    # Currency symbols and codes
    CURRENCIES = {
        'GBP': '£',
        'USD': '$',
        'EUR': '€',
        'BRL': 'R$',
        'JPY': '¥',
        'TRY': '₺'
    }

    # Transaction limits
    MIN_TRANSACTION = 300
    MAX_TRANSACTION = 5000

    # Fee structure
    FEE_STRUCTURE = {
        (0, 500): 0.035,
        (500, 1500): 0.027,
        (1500, 2500): 0.02,
        (2500, float('inf')): 0.015
    }

    def __init__(self):
        self.exchange_rates = self.get_latest_rates()

    def get_latest_rates(self):
        """Fetch latest exchange rates from API"""
        try:
            # Using free currency API
            response = requests.get('https://api.exchangerate-api.com/v4/latest/USD')
            rates = response.json()['rates']
            return rates
        except:
            # Fallback rates (update as needed)
            return {
                'USD': 1.0,
                'GBP': 0.83,
                'EUR': 0.95,
                'BRL': 5.20,
                'JPY': 134.50,
                'TRY': 18.75
            }

    def convert_currency(self, amount, from_currency, to_currency):
        """Convert currency with fee calculation"""
        if amount < self.MIN_TRANSACTION:
            raise ValueError(f"Minimum transaction is {self.MIN_TRANSACTION}")
        if amount > self.MAX_TRANSACTION:
            raise ValueError(f"Maximum transaction is {self.MAX_TRANSACTION}")

        # Calculate conversion
        amount_in_usd = amount / self.exchange_rates[from_currency]
        converted_amount = amount_in_usd * self.exchange_rates[to_currency]

        # Calculate fee
        fee_percentage = self.get_fee_percentage(amount)
        fee_amount = amount * fee_percentage
        fee_in_usd = fee_amount / self.exchange_rates[from_currency]

        return {
            'converted_amount': round(converted_amount, 2),
            'fee_percentage': fee_percentage,
            'fee_amount': round(fee_amount, 2),
            'fee_in_usd': round(fee_in_usd, 2),
            'net_amount': round(converted_amount - fee_amount, 2)
        }

    def get_fee_percentage(self, amount):
        """Get fee percentage based on amount"""
        for (min_val, max_val), fee in self.FEE_STRUCTURE.items():
            if min_val <= amount < max_val:
                return fee
        return 0.035  # Default fee