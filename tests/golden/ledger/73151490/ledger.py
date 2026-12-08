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


LOCALE_CONFIG = {
    "en_US": {
        "header": ["Date", "Description", "Change"],
        "date_fmt": "%m/%d/%Y",
        "thou_sep": ",",
        "dec_sep": ".",
        "neg_format": "({}{})",
        "pos_format": "{}{} ",
    },
    "nl_NL": {
        "header": ["Datum", "Omschrijving", "Verandering"],
        "date_fmt": "%d-%m-%Y",
        "thou_sep": ".",
        "dec_sep": ",",
        "neg_format": "{} -{} ",
        "pos_format": "{} {} ",
    }
}

CURRENCY_SYMBOL = {
    "USD": "$",
    "EUR": "€"
}


def _sort_entries(entries):
    return sorted(entries, key=lambda e: (e.date, e.change, e.description))


def _format_date(entry, date_pattern):
    return entry.date.strftime(date_pattern)


def _truncate_description(text: str) -> str:
    if len(text) > 25:
        return text[:22] + "..."
    return text.ljust(25)


def _format_amount(cents: int, symbol, thou_sep, dec_sep, neg_format, pos_format):
    is_negative = cents < 0
    amount = abs(cents)
    dollars = amount // 100
    cent_part = amount % 100

    parts = []
    while True:
        parts.insert(0, str(dollars % 1000))
        dollars = dollars // 1000
        if dollars == 0:
            break
    int_str = thou_sep.join(parts)
    raw = f"{int_str}{dec_sep}{cent_part:02d}"

    if is_negative:
        amount_str = neg_format.format(symbol, raw)
    else:
        amount_str = pos_format.format(symbol, raw)
    return amount_str.rjust(13)


def format_entries(currency, locale, entries):
    cfg = LOCALE_CONFIG[locale]
    sym = CURRENCY_SYMBOL[currency]
    date_pattern = cfg["date_fmt"]
    thou_sep = cfg["thou_sep"]
    dec_sep = cfg["dec_sep"]
    neg_fmt = cfg["neg_format"]
    pos_fmt = cfg["pos_format"]

    h_date, h_desc, h_change = cfg["header"]
    header_row = f"{h_date.ljust(10)} | {h_desc.ljust(25)} | {h_change.ljust(13)}"

    sorted_items = _sort_entries(entries)
    lines = [header_row]
    for entry in sorted_items:
        date_str = _format_date(entry, date_pattern)
        desc_str = _truncate_description(entry.description)
        change_str = _format_amount(entry.change, sym, thou_sep, dec_sep, neg_fmt, pos_fmt)
        row = f"{date_str} | {desc_str} | {change_str}"
        lines.append(row)
    return "\n".join(lines)