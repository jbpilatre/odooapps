{
    'name': 'OHADA - Accounting',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Starting point of the OHADA accounting modules of Odoo Mates: the OHADA localization of Odoo '
               'Community with Odoo Mates Accounting today; SYSCOHADA financial statements, the VAT return, '
               'withholding taxes and bank statements planned',
    'description': 'Installs the OHADA localization of Odoo Community (l10n_syscohada) together with Odoo Mates '
                   'Accounting (om_account_accountant). This is the starting point of the OHADA modules of Odoo '
                   'Mates: SYSCOHADA financial statements, the VAT return, withholding taxes and bank statements '
                   'are planned and not available yet. Tell us what your company needs first by commenting on the '
                   'pull request on GitHub or writing to odoomates@gmail.com.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['bj', 'bf', 'cm', 'cf', 'km', 'cg', 'ci', 'ga', 'gn', 'gw', 'gq', 'ml', 'ne', 'cd', 'sn', 'td', 'tg'],
    'depends': [
        'l10n_syscohada',
        'om_account_accountant',
    ],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
