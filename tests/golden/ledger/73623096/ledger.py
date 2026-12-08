# -*- coding: utf-8 -*-

from datetime import datetime


class LedgerEntry:
    def __init__(self):
        self.date = None
        self.description = None
        self.change = None


def create_entry(date, description, change):
    entry = LedgerEntry()
    entry.date = datetime.strptime(date, "%Y-%m-%d")
    entry.description = description
    entry.change = change
    return entry


def format_entries(currency, locale, entries):
    symbols = {
        "USD": "$",
        "EUR": "€"
    }

    symbol = symbols[currency]

    if locale == "en_US":
        header = (
            "Date       | Description               | Change       "
        )
        date_format = "%m/%d/%Y"
    else:
        header = (
            "Datum      | Omschrijving              | Verandering  "
        )
        date_format = "%d-%m-%Y"

    result = [header]

    sorted_entries = sorted(
        entries,
        key=lambda entry: (
            entry.date,
            entry.description,
            entry.change
        )
    )

    for entry in sorted_entries:
        date_text = entry.date.strftime(date_format)

        description = entry.description

        if len(description) > 25:
            description = description[:22] + "..."

        description = description.ljust(25)

        amount = abs(entry.change) / 100

        if locale == "en_US":
            formatted_amount = f"{amount:,.2f}"

            if entry.change < 0:
                change_text = f"({symbol}{formatted_amount})"
            else:
                change_text = f"{symbol}{formatted_amount} "

        else:
            formatted_amount = f"{amount:,.2f}"

            formatted_amount = (
                formatted_amount
                .replace(",", "TEMP")
                .replace(".", ",")
                .replace("TEMP", ".")
            )

            if entry.change < 0:
                change_text = f"{symbol} -{formatted_amount} "
            else:
                change_text = f"{symbol} {formatted_amount} "

        change_text = change_text.rjust(13)

        result.append(
            f"{date_text} | {description} | {change_text}"
        )

    return "\n".join(result)