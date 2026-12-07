{
    'name': 'Kenya - Income Tax Withholding',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Income tax withholding of Kenya: professional, management and training fees, contractual fees, '
               'rent, residential rent and non-residents, withheld on payment, register and iTax withholding sheet',
    'description': 'The income tax a Kenyan company withholds from its payments: withholding taxes at the rates '
                   'published by KRA (5 % management, professional and training fees, 3 % contractual fees, 10 % '
                   'rent of immovable property, 7.5 % residential rental income, 20 % management or professional '
                   'fees paid to non-residents), each with the nature of the transaction, withheld when the vendor '
                   'bill is paid and credited to Withholding Tax Payable; the register of the tax withheld per '
                   'payment; and the iTax withholding sheet of a period (CSV: PIN and name of the withholdee, '
                   'nature of the transaction, date of payment, invoice number, gross amount, rate, tax withheld), '
                   'with the withholdees without a KRA PIN flagged. Built on the withholding taxes of Odoo '
                   'Community (l10n_account_withholding_tax). The VAT withheld (2 %) stays in the Kenyan '
                   'localization.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['ke'],
    'depends': ['l10n_ke', 'l10n_account_withholding_tax'],
    'data': [
        'security/ir.access.csv',
        'views/wht_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
