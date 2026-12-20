#!/usr/bin/env python3
"""Example quote arithmetic. Edit values; human verifies before sending."""
hours,rate,materials=12,45,180
subtotal=hours*rate+materials; discount=subtotal*0.05; taxable=subtotal-discount; vat=taxable*0.22
print(f'Subtotal {subtotal:.2f} EUR'); print(f'Discount 5% {discount:.2f} EUR')
print(f'Taxable {taxable:.2f} EUR'); print(f'VAT 22% {vat:.2f} EUR'); print(f'Total {taxable+vat:.2f} EUR')
