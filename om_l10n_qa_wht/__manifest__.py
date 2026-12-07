{
    'name': 'Qatar - Withholding Tax',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Qatar withholding tax on payments to non-residents: royalties, technical fees, interest, '
               'commissions, brokerage, directors\' and attendance fees, services; monthly statement, register and '
               'reconciliation to the withholding tax payable account',
    'description': 'Withholding tax of Qatar (Income Tax Law No. 24 of 2018) on the payments to non-residents '
                   'without a permanent establishment in Qatar: a withholding tax per type of payment (royalties, '
                   'technical fees, interest, commissions, brokerage fees, directors\' fees, attendance fees, other '
                   'services used in Qatar) at 5 %, withheld when the vendor bill is paid and credited to Withholding '
                   'Tax Payable; the monthly statement per payee and type of payment, prepared for the withholding '
                   'tax statement on the Dhareeba portal, with its due date; the register of the tax withheld per '
                   'payment; the reconciliation of the tax withheld to the balance of the withholding tax payable '
                   'account with the difference shown; checks of the payees; and an Excel export. A preparation '
                   'report: the statement is filed by the company on Dhareeba. Built on the withholding taxes of '
                   'Odoo Community (l10n_account_withholding_tax).',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['qa'],
    'depends': ['l10n_qa', 'l10n_account_withholding_tax'],
    'data': [
        'security/ir.access.csv',
        'views/account_tax_views.xml',
        'views/wht_register_views.xml',
        'views/wht_statement_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
