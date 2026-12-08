# -*- coding: utf-8 -*-
from datetime import datetime
from functools import partial
from itertools import repeat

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

_SCHEME = {
 'fields': (
    { 'label': 'date',        'key' : lambda x: x.date },
    { 'label': 'description', 'key' : lambda x: x.description },
    { 'label': 'change',      'key' : lambda x: x.change }
  )
}

_CONFIG = {
    'currency': {
        'USD': {
            'symbol': u'$'
        },
        'EUR': {
            'symbol': u'€'
        }
    },
}
_LOCALE_CONFIG = {
        'en_US': {
            'date_fmt': '%m/%d/%Y',            # 月/日/年
            'currency_fmt': {
                'minus': '({symbol}{base})',
                'plus': '{symbol}{base} '
            },
            'headers': (
                'Date', 'Description', 'Change'
            ),
        },
        'nl_NL': {
            'date_fmt': '%d-%m-%Y',            # 日-月-年
            'currency_fmt': {
                'minus': '{symbol} -{base} ',
                'plus': '{symbol} {base} '
            },
            'headers': ('Datum', 'Omschrijving', 'Verandering'),
        }
    }
def format_entries(currency, locale, entries):
    default_align = str.ljust
    currency_config = _CONFIG['currency'][currency]
    locale_config = _LOCALE_CONFIG[locale]
        
    def redner_date(date):
        return date.strftime(locale_config['date_fmt'])
    
    def render_description(description):
        isTruncated = len(description) > 25
        return description[:22] + "..." if isTruncated else \
        description

    def retnder_change(change):
        # en_US locale first
        abs_val = abs(change) / 100
        base = f"{abs_val:,.2f}" # ex: "1,234.56"

        if locale == 'nl_NL':
            # `,` -> `.`, then `.` -> `,`
            # 1,234.56 -> 1.234@56 -> 1.234,56
            base = base.replace(',', '@').replace('.', ',').replace('@', '.')

        symbol = currency_config['symbol']
        curr_fmt = locale_config['currency_fmt']
        output_fmt = curr_fmt['minus'] if change < 0 else curr_fmt['plus']        
        
        return output_fmt.format(symbol=symbol, base=base)

    # Extraction map for record sorting and field tracking
    field_names = locale_config['headers']
    field_keys = lambda x: (x.date, x.description, x.change)
    field_extractors = (redner_date, render_description, retnder_change)
    
    # Layout rules and field alignment definitions
    field_paddings = (10, 25, 13)
    field_alignment = (str.ljust, str.ljust, str.rjust)
    
    # Bindings field and its extractor
    extract_fields = lambda entry: (
        extract(field) for 
        extract, field in 
        zip(field_extractors, field_keys(entry))
    )

    header_format = (field_names, field_paddings)
    row_formator = lambda entry : \
        (extract_fields(entry), field_paddings , field_alignment)

    # Compile cells in one line
    render_cells = lambda contents, paddings, \
            aligns=repeat(default_align): (
        ' | '.join(
            align(text, width)
            for text, width, align
            in zip(contents, paddings, aligns)
        )
    )
    # Compile cells with entry 
    render_row = lambda entry : render_cells(*row_formator(entry))
   
    # Sort entries uniformly before rendering
    entries.sort(key=field_keys)
    
    # Build sections and merge components into the final table string
    header = render_cells(*header_format)
    table_body = '\n'.join(render_row(entry) for entry in entries)
    table_components = (c for c in (header, table_body) if c)

    return '\n'.join(table_components)

