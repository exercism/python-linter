""" Module Desc """
from datetime import datetime
from dataclasses import dataclass, field

DATE_WIDTH = 10
DESC_WIDTH = 25
CHANGE_WIDTH = 13
SEPARATOR = ' | '
LINE_SEPARATOR = '\n'

@dataclass(order=True)
class LedgerEntry:
    """ Class for holding ledger info """
    date: str = field(init=False)
    change: int = None
    description: str = None
    datetime: str = None


    def __post_init__(self):
        if datetime:
            self.date = datetime.strptime(self.datetime, '%Y-%m-%d')
        else:
            self.date = None

    def get_formatted_date(self, locale: str) -> str:
        match locale:
            case "nl_NL":                
                return self.date.strftime("%d-%m-%Y")
            case _:
                return self.date.strftime("%m/%d/%Y")

    def get_formatted_desc(self) -> str:
        if len(self.description) > 25:
            return self.description[:22] + "..."
        else:
            return self.description

    def get_formatted_change(self, locale: str, currency: str) -> str:
        out = ""
        cur = "$"
        if currency == "EUR":
            cur = "€"
        
        match locale:
            case "nl_NL":
                out = f"{cur} {self.change / 100:,.2f}"
                out = out.translate(str.maketrans({',': '.', '.': ','}))
           
                out += " "
            case _:
                out = f"{cur}{abs(self.change) / 100:,.2f}"
                if self.change < 0:
                    out = f"({out})"
                else:
                    out += " "
        return out


def create_entry(date, description, change):
    return LedgerEntry(change, description, date)


def generate_header(local: str) -> []:    
    header = []
    match local:
        case "nl_NL":
            # Generate Header Row
            date = 'Datum'
            desc = 'Omschrijving'
            change = 'Verandering'
        case _:
            # Generate Header Row
            date = "Date"
            desc = "Description"
            change = "Change"
    header.append(f"{date:<{DATE_WIDTH}}")
    header.append(f"{desc:<{DESC_WIDTH}}")
    header.append(f"{change:<{CHANGE_WIDTH}}")
    return header


def format_entries(currency, locale, entries):
    rows = [generate_header(locale)]
    entries.sort()
    for entry in entries:
        row = []
        row.append(entry.get_formatted_date(locale))
        row.append(f"{entry.get_formatted_desc():<{DESC_WIDTH}}")
        row.append(f"{entry.get_formatted_change(locale, currency):>{CHANGE_WIDTH}}")
        rows.append(row)    
    return LINE_SEPARATOR.join([SEPARATOR.join(row) for row in rows])
