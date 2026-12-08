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


def format_entries(currency, locale, entries):
    '''
    Returns a string of formatted lines for the given currency, locale & entries
    @param currency - either 'EUR' or 'USD'
    @param locale - 'en_US' or 'nl_NL'
    @param entries - a list of LedgerEntry objects each containing a date,
    description and change amount
    @returns - astring consisting of a formatted header and line for each
    entry
    '''
    # Format the header - requires locale
    table = [format_header(locale)]

    # Format the entry lines & return formatted string
    symbol = '$' if currency == 'USD' else '€'
    
    # sort the entries - change within descriptionm
    entries = sorted(entries, key=lambda x: (x.description, x.change))
    for entry in entries:
        table.append(format_entry(entry, symbol, locale))
    return '\n'.join(table)

def format_header(locale):
    '''
    Formats the header line according to the locale information
    @param locale - 'en_US' or 'nl_NL'
    @return - an appropriately formatted header string
    '''
    if locale == 'en_US':
        date, description, change = 'Date', 'Description', 'Change'
    else:
        date, description, change = 'Datum', 'Omschrijving', 'Verandering'
    return f'{date:<11}| {description:<25} | {change:<13}'

def format_entry(entry, symbol, locale):
    '''
    Creates a formatted entry for this transaction
    @param entry - a LedgerEntry object with date, description and
    change amount
    @param symbol - currency symbol: '$' or '€'
    @param locale - 'en_US' or 'nl_NL'
    @return - a suitably formatted string
    '''
    # Extract and format date
    date = entry.date
    if locale == 'en_US': # needs to be mm/dd/yyyy
        date = date.strftime(f'%m/%d/%Y')
    else:  # now dd-mm-yyyy
        date = date.strftime(f'%d-%m-%Y')

    # Extract and format description & truncate if necessary
    desc = entry.description
    if len(desc) > 25:
        desc = desc[:22] + '...'

    # Extract and format change amount - varies with locale and sign
    change = entry.change / 100
    if locale == 'en_US':
        if change >= 0:
            change = f'{symbol}{change:,.2f} '
        else:
            change = abs(change)
            change = f'({symbol}{change:,.2f})'
    else:  # Netherlands locale - alter thousands sep & decimal point
        change = f'{symbol} {change:,.2f} '.replace(',','X')\
                 .replace('.',',').replace('X','.')
        
    return f'{date:<11}| {desc:<25} | {change:>13}'





