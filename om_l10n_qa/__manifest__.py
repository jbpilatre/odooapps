{
    'name': 'Qatar - Accounting',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Qatari accounting modules of Odoo Mates: withholding tax, corporate income tax working paper, '
               'bank statements of the Qatari banks, IFRS statements and cheque printing, with Odoo Mates Accounting',
    'description': 'Installs the Qatari localization of Odoo Community (l10n_qa) with Odoo Mates Accounting '
                   '(om_account_accountant) and the Qatari modules of Odoo Mates: the withholding tax on payments to '
                   'non-residents with its monthly statement and reconciliation, the corporate income tax working '
                   'paper, the import of the statements of the Qatari banks, the IFRS financial statements in English and '
                   'Arabic and the Qatari cheque in Arabic and English. The returns are preparation reports '
                   'with Excel exports for the Dhareeba portal, not direct e-filing; VAT is not in force in Qatar. '
                   'Tell us what your company needs next by commenting on the pull request on GitHub or writing to odoomates@gmail.com.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['qa'],
    'depends': [
        'l10n_qa',
        'om_l10n_gcc',
        'om_account_accountant',
        'om_l10n_qa_wht',
        'om_l10n_qa_corporate_tax',
        'om_l10n_qa_bank_statement',
        'om_l10n_qa_reports',
        'om_l10n_qa_check_printing',
    ],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
