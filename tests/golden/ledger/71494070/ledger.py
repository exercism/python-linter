# -*- coding: utf-8 -*-
from datetime import datetime
from dataclasses import dataclass, field

DateWidth = 10
DescWidth = 25
ChangeWidth = 13
Separator = ' | '
LineSeparator = '\n'

@dataclass(order=True)
class LedgerEntry:
    date: str = field(init=False)
    change: int = None
    description: str = None
    datetime: str = None


    def __post_init__(self):
        if datetime:
            self.date = datetime.strptime(self.datetime, '%Y-%m-%d')
        else:
            self.date = None

    def getFormatedDate(self, locale: str) -> str:
        match locale:
            case "nl_NL":                
                return self.date.strftime("%d-%m-%Y")
            case _:
                return self.date.strftime("%m/%d/%Y")

    def getFormatedDesc(self) -> str:
        if len(self.description) > 25:
            return self.description[:22] + "..."
        else:
            return self.description

    def getFormattedChange(self, locale: str, currency: str) -> str:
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

def generateHeader(local: str) -> []:    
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
    header.append(f"{date:<{DateWidth}}")
    header.append(f"{desc:<{DescWidth}}")
    header.append(f"{change:<{ChangeWidth}}")
    return header

def format_entries(currency, locale, entries):
    rows = [generateHeader(locale)]
    entries.sort()
    for entry in entries:
        row = []
        row.append(entry.getFormatedDate(locale))
        row.append(f"{entry.getFormatedDesc():<{DescWidth}}")
        row.append(f"{entry.getFormattedChange(locale, currency):>{ChangeWidth}}")
        rows.append(row)    
    return LineSeparator.join([Separator.join(row) for row in rows])


