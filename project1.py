import datetime
from decimal import Decimal
import re


DATE_FORMAT = '%Y-%m-%d'

goods = {
    'meat': [
        {
            'amount': Decimal('3'),
            'expiration_date': datetime.date(2026, 1, 1)
        }
    ]
}


def add(items, title, amount, expiration_date=None):
    if title is None:
        return

    if title not in items:
        items[title] = []

    exp_date = None
    if expiration_date:
        exp_date = datetime.datetime.strptime(expiration_date, DATE_FORMAT).date()

    amount_decimal = Decimal(str(amount))

    items[title].append({
        'amount': amount_decimal,
        'expiration_date': exp_date
    })


def add_by_note(items, note):
    parts = note.split()

    last_part = parts[-1]
    expiration_date = None

    date_pattern = r'^\d{4}-\d{2}-\d{2}$'
    if re.match(date_pattern, last_part):
        expiration_date = last_part
        parts = parts[:-1]
    
    amount = None
    if parts:
        try:
            amount = Decimal(parts[-1])
            parts = parts[:-1]
        except:
            amount = Decimal('1')
    
    product_name = ' '.join(parts) if parts else 'Unknown'
    
    add(items, product_name, amount, expiration_date)


def find(items, needle):
    results = []
    
    for product_name in items.keys():
        if needle.lower() in product_name.lower():
            results.append(product_name)
    
    return results


def amount(items, needle):
    found_products = find(items, needle)

    total_amount = Decimal('0')
    for product_name in found_products:
        batches = items[product_name]
        for batch in batches:
            total_amount += batch['amount']
    
    return total_amount
