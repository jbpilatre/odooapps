{
    'name': 'France - CA3 Return Checks',
    'summary': 'Consistency checks and credit allocation controls for French CA3 VAT returns',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'author': 'Joachim Buron Pilâtre, Odoo Mates',
    'maintainer': 'Odoo Mates, Joachim Buron Pilâtre <jbpilatre@gmail.com>',
    'support': 'odoomates@gmail.com',
    'website': 'https://github.com/jbpilatre/odooapps',
    'license': 'LGPL-3',
    'depends': [
        'om_account_tax_return',
        'om_l10n_fr_reports',
    ],
    'data': [
        'views/tax_return.xml',
    ],
    'installable': True,
    'auto_install': True,
}
