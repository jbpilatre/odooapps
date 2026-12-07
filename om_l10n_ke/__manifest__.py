{
    'name': 'Kenya - Accounting',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'All the Kenyan modules of Odoo Mates in one install: M-Pesa and bank statements, VAT3 return '
               'sheets for iTax, income tax withholding, IFRS financial statements and capital allowances',
    'description': 'Installs every Kenyan accounting module of Odoo Mates together with Odoo Mates Accounting: the '
                   'import of the M-Pesa business statements and of the statements of the Kenyan banks, the monthly '
                   'VAT3 return with its iTax sheets and the withholding VAT credits, the income tax withholding on '
                   'payments with its register and iTax sheet, the IFRS financial statements with the Kenyan chart '
                   'mapped and the capital allowances of the Second Schedule, on top of the Kenyan localization of '
                   'Odoo Community. Each module can also be installed on its own.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['ke'],
    'depends': [
        'l10n_ke',
        'om_account_accountant',
        'om_l10n_ke_bank_statement',
        'om_l10n_ke_vat',
        'om_l10n_ke_wht',
        'om_l10n_ke_reports',
        'om_l10n_ke_asset',
    ],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
