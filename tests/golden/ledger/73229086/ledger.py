# -*- coding: utf-8 -*-
from datetime import datetime


class LedgerEntry:
    def __init__(self, date, description, change):
        self.date = date
        self.description = description
        self.change = change


def create_entry(date, description, change):
    entry = LedgerEntry(datetime.strptime(date, "%Y-%m-%d"), description, change)
    return entry


def get_description(description, table, width=25):
    if len(description) > width:
        table += description[: width - 3] + "..."
    else:
        table += description.ljust(width)
    table += " | "
    return table

def header_row(date_title, description_title, change_title):
    table = date_title.ljust(11)
    description_title = "| " + description_title
    table += description_title.ljust(28)
    change_title = "| " + change_title
    table += change_title.ljust(15)
    return table

def format_date(date, locale):
    if locale == "en_US":
        formated_date = datetime.strftime(date, "%m/%d/%Y")
    elif locale == "nl_NL":
        formated_date = datetime.strftime(date, "%d-%m-%Y")
    return formated_date

def format_change(change, currency, locale, table):
    if currency == "USD":
        symbole = "$"
    elif currency == "EUR":
        symbole = "€"
    if locale == "en_US":
        change_str = ""
        if change < 0:
            change_str = "("
        change_str += symbole
        change_str += f"{abs(change) / 100:,.2f}"
        if change < 0:
            change_str += ")"
        else:
            change_str += " "
    elif locale == "nl_NL":
        change_str = symbole + " "
        if change < 0:
            change_str += "-"
        val = f"{abs(change) / 100:,.2f}"
        echange = str.maketrans(",.",".,")
        change_str += f"{val.translate(echange)}"
        change_str += " "
    change_str = change_str.rjust(13)
    table += change_str
    return table

def format_entries(currency, locale, entries):
    if locale == "en_US":
        table = header_row("Date", "Description", "Change")
    elif locale == "nl_NL":
        table = header_row("Datum", "Omschrijving", "Verandering")
    entries = sorted(
        entries, key=lambda entry: (entry.date, entry.change, entry.description)
    )
    for entry in entries:
        table += "\n"
        # Write date
        date_str = format_date(entry.date, locale)
        table += date_str
        table += " | "
        # Write entry description to table
        # Truncate if necessary
        table = get_description(entry.description, table)
        table = format_change(entry.change, currency, locale, table)     
    return table