{
    'name': 'Chile - Accounting',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'All the Chilean modules of Odoo Mates in one install: honorarios withholding and DJ 1879, F29 '
               'monthly records, purchase and sales register (RCV), Balance de 8 columnas and IFRS statements, tax '
               'depreciation, bank statement import',
    'description': 'Installs every Chilean accounting module of Odoo Mates together with Odoo Mates Accounting: the '
                   'honorarios withholding at the rate of the year with the DJ 1879 data, the monthly F29 prepared '
                   'from the books, the import and reconciliation of the purchase and sales register (RCV) of the '
                   'SII, the Balance de 8 columnas and the IFRS statements with the Chilean chart mapped, the tax '
                   'depreciation register and the import of the bank statements of Banco BICE, on top of the Chilean '
                   'localization of Odoo Community. Each module can also be installed on its own. The statements of '
                   'the other Chilean banks wait for samples; SII electronic documents (DTE) are planned.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['cl'],
    'depends': [
        'l10n_cl',
        'om_account_accountant',
        'om_l10n_cl_honorarios',
        'om_l10n_cl_f29',
        'om_l10n_cl_rcv',
        'om_l10n_cl_reports',
        'om_l10n_cl_asset',
        'om_l10n_cl_bank_statement',
    ],
    'data': [
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
