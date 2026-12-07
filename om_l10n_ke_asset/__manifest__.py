{
    'name': 'Kenya - Capital Allowances',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Capital allowances of the Second Schedule asset by asset next to the book depreciation of Odoo Mates '
               'assets: classes and rates, first year rates, straight line on cost, balancing deductions and charges',
    'description': 'Keep the capital allowances of the Kenyan Income Tax Act as a register beside the books: the '
                   'classes of the Second Schedule with their rates (machinery used for manufacture, hospital '
                   'equipment, ships and aircraft, hotel, manufacturing and hospital buildings, petroleum storage and '
                   'farm works 50% in the first year of use then 25%; motor vehicles, computers and software, filming '
                   'equipment 25%; furniture, telecommunications equipment, other machinery, commercial, industrial '
                   'and educational buildings, docks, fibre optic rights and spectrum licences 10%), straight line on '
                   'the cost, one register per year of income built asset by asset from the assets (date first '
                   'used, cost, disposals), the balancing deduction or charge in the year of disposal, the comparison '
                   'with the book depreciation and the lock of a year. Nothing of the register is booked in the '
                   'ledger.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['ke'],
    'depends': ['om_account_asset', 'l10n_ke'],
    'data': [
        'security/ir.access.csv',
        'data/allowance_class_data.xml',
        'views/allowance_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
