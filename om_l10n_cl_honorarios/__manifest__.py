{
    'name': 'Chile - Honorarios Withholding',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Withholding on boletas de honorarios at the rate of the year of the bill (Ley 21.133: 15.25 % in '
               '2026, 16 % in 2027, 17 % from 2028), monthly total for the F29 and the yearly data of the sworn '
               'statement DJ 1879 per provider, in Excel and CSV',
    'description': 'The second category withholding a Chilean company makes on the boletas de honorarios it '
                   'receives: the rate table of Ley 21.133 by year (10.75 % in 2020 up to 15.25 % in 2026, 16 % '
                   'in 2027 and 17 % from 2028), the 2027 and 2028 taxes added next to the taxes of the Chilean '
                   'localization of Odoo Community (same tax group, account and tax grids), the withholding tax of '
                   'a draft vendor bill switched to the rate of the year of its bill date (posted bills are never '
                   'changed), the register of the withholdings of the posted bills with the monthly total of F29 '
                   'code 151, and the yearly summary per provider for the sworn statement DJ 1879 (RUT, name, '
                   'fees, withholding, withholding updated with the factors of the SII, months with fees), '
                   'exported to Excel and CSV. Electronic, paper and third-party boletas are all counted.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['cl'],
    'depends': ['l10n_cl'],
    'data': [
        'security/ir.access.csv',
        'views/honorarios_views.xml',
        'wizard/dj1879_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
