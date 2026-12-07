{
    'name': 'Qatar - Corporate Income Tax',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Qatar corporate income tax working paper: accounting profit, tax adjustments, losses carried '
               'forward, exempt share of Qatari and GCC owners, 10 % tax, figures for the Dhareeba return, '
               'reconciliation, Excel',
    'description': 'Prepares the corporate income tax return of Qatar (Income Tax Law No. 24 of 2018) for a tax '
                   'year from the books: the accounting profit before tax from the financial statements, the tax '
                   'adjustments from the accounts carrying the tags of the adjustment categories (fines and '
                   'penalties, goodwill depreciation, donations above 3 % of the net income, other non-deductible '
                   'expenses, exempt income) and manual adjustments kept when it is computed again, the tax losses '
                   'carried forward for up to five years, the share of the profit of the Qatari and GCC owners '
                   'that is exempt, the tax at 10 %, the tax already paid, the reconciliation from the net profit '
                   'of the accounts to the tax for the accountant and the auditor, a working paper in Excel, and '
                   'the lock of the year once filed. A preparation report: the return is filed by the company on '
                   'Dhareeba. No journal entry is posted.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['qa'],
    'depends': ['l10n_qa', 'om_account_ifrs'],
    'data': [
        'security/ir.access.csv',
        'data/cit_category_data.xml',
        'views/cit_return_views.xml',
        'views/cit_category_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
