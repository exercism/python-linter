"""Format financial ledger entries according to locale and currency conventions."""
# -*- coding: utf-8 -*-
from datetime import datetime
HEADERS = {
    "nl_NL": ( "Datum", "Omschrijving", "Verandering"),
    "en_US": ( "Date", "Description", "Change") 
    }

class LedgerEntry:  # Pylint: disable=too-few-public-methods
    """Represent a single entry in a financial ledger."""
    def __init__(self, date, description, change):
        """Create a ledger entry from a date, description, and amount."""
        self.date = datetime.strptime(date, '%Y-%m-%d')
        self.description = description
        self.change = change

    def __lt__(self,other):
        """Compare ledger entries for sorting."""
        return (
            self.date,
            self.description,
            self.change
        ) < (
            other.date,
            other.description,
            other.change
        )    

def create_entry(date, description, change):
    """Create and return a ledger entry."""
    return LedgerEntry(date, description, change)

def format_entries(currency, locale ,entries):
    """Return a formatted ledger report for the specified locale and currency."""
    table = []
    h_date, h_description, h_change = HEADERS[locale]
    table.append(f"{h_date:<11}| {h_description:<26}| {h_change:<13}")
    sorted_entries = sorted(entries)
    for entry in sorted_entries:        
        # Compose entry date 
        date_format = "%m/%d/%Y" if locale == "en_US" else "%d-%m-%Y"
        f_date = entry.date.strftime(date_format)
        # Compose entry description, truncate if necessary
        f_description = (
            entry.description.ljust(25) if len(entry.description) <= 25 
            else f"{entry.description[:22]}..."
        )
        # Compose entry change 
        f_currency = "$" if currency == "USD" else u"€"
        if locale == "en_US":
            if entry.change < 0:
                f_change = f"({f_currency}{abs(entry.change)/100:,.2f})".rjust(13)
            else:
                f_change = f"{f_currency}{abs(entry.change)/100:,.2f}".rjust(12)+" "
        else:
            eu_change = f"{abs(entry.change/100):,.2f}".replace(",","X").replace(".",",").replace("X", ".")
            f_sign = "-" if entry.change < 0 else ""
            f_change = f"{f_currency} {f_sign}{eu_change}".rjust(12)+" "
        # Write on table    
        table.append(f"{f_date} | {f_description} | {f_change}")
    return "\n".join(table)