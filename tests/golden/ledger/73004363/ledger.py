# -*- coding: utf-8 -*-
from datetime import datetime


class LedgerEntry:
    def __init__(self):
        self.date = None
        self.description = None
        self.change = None

def create_entry(date, description, change):
    entry = LedgerEntry()
    entry.date = datetime.strptime(date, '%Y-%m-%d')
    entry.description = description
    entry.change = change
    return entry
    
def head_row(locale):
    head = {'en_US': ('Date', 'Description', 'Change'), 
           'nl_NL': ('Datum', 'Omschrijving', 'Verandering')}

    return f'{head[locale][0]:11}| {head[locale][1]:26}| {head[locale][2]:13}'
    
def write_date(locale, entry):
    # Write entry date to table
    day = f'{entry.date.day:02}'
    month = f'{entry.date.month:02}'
    year = f'{entry.date.year:04}'

    date_dict = {'en_US': f'{month}/{day}/{year}', 
                'nl_NL': f'{day}-{month}-{year}'}

    return date_dict[locale] + ' | '

'''oder einfacher:
def write_date(locale, entry):
    formats = {
        'en_US': '%m/%d/%Y',
        'nl_NL': '%d-%m-%Y'
    }

    return entry.date.strftime(formats[locale]) + ' | '
'''

def entry_change(currency, locale, entry):
    currency_dict = {'USD': '$', 'EUR': u'€'}
    curr = currency_dict[currency]
    change = abs(entry.change) / 100

    if locale == 'en_US':
        change_str = f'{curr}{change:,.2f}'
        change_str = f'({change_str})' if entry.change < 0 else f'{change_str} ' # ' ' whitespace because of )
    else:
        change_str = f'{change:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
        change_str = f'{curr} -{change_str} ' if entry.change < 0 else f'{curr} {change_str} ' # ' ' whitespace because of -

    return f'{change_str:>13}'

def next_entry(entries):
    entries = sorted(entries, key= lambda entry: (entry.date, entry.change, entry.description))
    return entries[0]

def write_entry(currency, locale, entries):
    entry = next_entry(entries)
    entries.remove(entry)
    
    # Write entry date to table
    table_entry = write_date(locale, entry)

    # Write entry description to table
    # Truncate if necessary
    desc = entry.description
    table_entry += f'{desc[:22]}... | ' if len(desc) > 25 else f'{desc:<25} | '

    # Write entry change to table
    table_entry += entry_change(currency, locale, entry)

    return table_entry
    
def format_entries(currency, locale, entries):
    # Generate Header Row
    table = [head_row(locale)]
    while len(entries) > 0:
        table.append(write_entry(currency, locale, entries))

    return '\n'.join(table_entry for table_entry in table)