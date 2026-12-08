# -*- coding: utf-8 -*-
from datetime import datetime


class LedgerEntry:
    def __init__(self, date, description, change):
        self.date = datetime.strptime(date, '%Y-%m-%d')
        self.description = description
        self.change = change

    @classmethod
    def generate_header_row(cls, locale):
    # Generate Header Row
        if locale == 'en_US':
            table = 'Date' + 7 * ' ' + '| Description' + 15 * ' ' + '| Change' + ' ' * 7
        elif locale == 'nl_NL':
            table = 'Datum' + ' ' * 6  + '| Omschrijving' + 14 * ' ' + '| Verandering' + ' ' * 2
        return table

    @classmethod
    def add_number(cls, number, kind):
        if kind == 'year':
            slots = 4
        else:
            slots = 2
        return '0' * max(slots - len(str(number)), 0) + str(number)
                
    def write_entry_date(self, locale):
        """Write entry date to table"""
        
        if locale == 'nl_NL':
            reverse = 1
            delimiter = '-'
        elif locale == 'en_US':
            reverse = -1
            delimiter = '/'
        day_str = self.add_number(self.date.day, 'day')
        month_str = self.add_number(self.date.month, 'month')
        date_str = delimiter.join([day_str, month_str][::reverse])
        date_str += delimiter + self.add_number(self.date.year, 'year')
        return date_str

    def write_entry_description_to_table(self):
        # Write entry description to table
        # Truncate if necessary
        description = ''
        if len(self.description) > 25:
            description += ''.join([self.description[i] for i in range(22)]) + '...'
        else:
            for i in range(25):
                if len(self.description) > i:
                    description += self.description[i]
                else:
                    description += ' '
        return description
    def write_entry_change(self, currency, locale):
    # Write entry change to table
        change_str = '$' * (currency == 'USD') + (currency == 'EUR') * u'€'
        if locale == 'nl_NL':
            change_str += ' ' + (self.change < 0) * '-'
        elif locale == 'en_US':
            change_str = '(' * (self.change < 0) + change_str
        change = abs(int(self.change / 100.0))
        parts = []
        while change > 0:
            parts.insert(0, str(change % 1000))
            change = change // 1000
        if locale == 'nl_NL':
            change_str += '0' * (len(parts) == 0) + '.'.join(parts) + ','
        elif locale == 'en_US':
            change_str += '0' * (len(parts) == 0) + ','.join(parts) + '.'
        change_str += '0' * (len(str(abs(self.change) % 100)) < 2) + str(abs(self.change) % 100)
        if locale == 'nl_NL':
            change_str += ' '
        elif locale == 'en_US':
            if self.change < 0:
                change_str += ')'
            else:
                change_str += ' '
        while len(change_str) < 13:
            change_str = ' ' + change_str
        return change_str
        
def create_entry(date, description, change):
    return LedgerEntry(date, description, change)

    
def find_next_entry_in_order(entries):
    # Find next entry in order
    min_entry_index = -1
    for i in range(len(entries)):
        entry = entries[i]
        if min_entry_index < 0:
            min_entry_index = i
            continue
        min_entry = entries[min_entry_index]
        if (entry.date < min_entry.date) or (
            entry.date == min_entry.date and
            (entry.change < min_entry.change or (
                entry.change == min_entry.change and
                entry.description < min_entry.description
            ))):
            min_entry_index = i
            continue
    return min_entry_index
    
def format_entries(currency, locale, entries):
    table = LedgerEntry.generate_header_row(locale)
    while len(entries) > 0:
        table += '\n'
        min_entry_index = find_next_entry_in_order(entries)
        entry = entries[min_entry_index]
        entries.pop(min_entry_index)
        table += entry.write_entry_date(locale) + ' | '
        table += entry.write_entry_description_to_table() + ' | ' + entry.write_entry_change(currency, locale)
    return table

