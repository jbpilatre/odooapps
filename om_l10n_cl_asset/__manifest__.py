{
    'name': 'Chile - Tax Depreciation',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Tax depreciation register of Chile next to the book depreciation: SII useful lives, accelerated '
               'depreciation (one third, one tenth) and instant depreciation of the Pro Pyme regime',
    'description': 'A yearly register of the tax depreciation of the fixed assets of a Chilean company, asset by '
                   'asset, next to the book depreciation of the assets module: the table of useful lives of the SII '
                   '(Resolución N° 43 of 2002, generic assets and construction industry) with the normal and '
                   'accelerated lives, the depreciation methods of the Ley sobre Impuesto a la Renta (normal, '
                   'accelerated one third of article 31 N° 5, accelerated one tenth of article 31 N° 5 bis, instant '
                   'depreciation of the Pro Pyme regime of article 14 D), a residual value of one peso, the first '
                   'year in proportion to the months of use and the tax value of the assets disposed of. The '
                   'difference with the book depreciation is the adjustment of the taxable income. Nothing is booked '
                   'in the ledger.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['cl'],
    'depends': ['om_account_asset', 'l10n_cl'],
    'data': [
        'security/ir.access.csv',
        'data/asset_class_data.xml',
        'views/tax_depreciation_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
