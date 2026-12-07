{
    'name': 'Qatar - Cheque Printing',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Qatari cheque layout with the amount in words in Arabic and English, riyals and dirhams, on the '
               'configurable cheque formats',
    'description': 'A ready Qatari cheque layout on the configurable cheque formats of Odoo Mates: the date, the '
                   'payee, the amount in figures, the amount in words in English (Twelve Thousand Qatari Riyals and '
                   'Fifty Dirhams Only) and in Arabic (فقط اثنا عشر ألف ريال قطري وخمسون درهماً لا غير) with the '
                   'Arabic forms of the riyal and the dirham after each number, written from right to left, and the '
                   'A/C Payee Only crossing. The Arabic words need no Arabic language installed. Positions to '
                   'calibrate with a test print on the cheques of your bank. Built on Odoo Community.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'countries': ['qa'],
    'images': ['static/description/banner.gif'],
    'depends': ['om_account_check_printing', 'l10n_qa'],
    'data': [
        'data/check_format_data.xml',
        'views/check_format_views.xml',
    ],
    'installable': True,
}
