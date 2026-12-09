{
    'name': 'Chile - F29 Monthly Records',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Monthly F29 of Chile from the books: VAT debits and credits by document type, common-use VAT in '
               'proportion, credit carried forward updated by the UTM, honorarios withholding, PPM, total to pay, '
               'checks, Excel and PDF',
    'description': 'The monthly F29 return of a Chilean company prepared from the posted documents and the Chilean '
                   'tax report of Odoo Community: the debit codes (invoices 503/502, boletas 110/111, debit notes '
                   '512/513, credit notes 509/510, exports 585/20, exempt sales 586/142, total 538), the credit codes '
                   '(invoices 519/520, supermarkets 761/762, fixed assets 524/525, credit and debit notes received '
                   '527/528 and 531/532, imports 534/535, purchases without credit 564/521, total 537), the '
                   'common-use VAT credited in the proportion of taxed sales of the year and the non-recoverable '
                   'VAT, the credit carried forward from the previous F29 updated by the variation of the UTM '
                   '(code 504, UTM values entered month by month), the VAT to pay (89) or the credit for next month '
                   '(77), the withholding on fees (151, from the Honorarios module when installed), the PPM (563 x '
                   '115 = 62) at the rate of the company and the total to pay (91); the credit and debit notes that '
                   'correct an earlier period on their own line, figures changed by hand kept, checks before filing, '
                   'the due date, Excel and PDF working papers and the filing with its folio. Built on the shared '
                   'Tax Returns module; the purchase type of the RCV module is used when it is installed.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['cl'],
    'depends': ['l10n_cl', 'om_account_tax_return'],
    'data': [
        'security/ir.access.csv',
        'views/f29_views.xml',
        'views/utm_views.xml',
        'views/res_config_settings_views.xml',
        'report/f29_report.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
