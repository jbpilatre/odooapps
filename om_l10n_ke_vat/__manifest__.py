{
    'name': 'Kenya - VAT3 Return Sheets',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Monthly VAT3 return of Kenya from the books: boxes 1 to 26, credit brought forward, withholding VAT '
               'credits with their certificates, checks, iTax sales, purchases and withholding sheets (CSV), Excel '
               'and PDF',
    'description': 'The monthly VAT3 return of Kenya per company: the boxes 1 to 26 of the Kenyan tax report of Odoo '
                   'Community read from the posted journal items, the credit carried forward by the return of the '
                   'month before brought forward in box 19, the withholding VAT credits of box 20 listed with the '
                   'withholding certificate number and date of each customer invoice, adjustments and figures '
                   'changed by hand kept on recompute, checks before filing (missing withholding '
                   'certificates, drafts, credit brought forward), the due date (the 20th of the next month), Excel '
                   'and PDF working papers, the filing with the iTax acknowledgement number and the payment '
                   'registration number, followed by the Tax Closing; and the iTax sheets: the CSV files of the '
                   'sales (sections B to E), purchases (F to J) and withholding credits (L) sections of the VAT3 '
                   'template of KRA, one row per invoice, to import into the template before uploading it on iTax. '
                   'Built on the shared Tax Returns module.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['ke'],
    'depends': ['l10n_ke', 'om_account_tax_return'],
    'data': [
        'security/ir.access.csv',
        'views/vat_return_views.xml',
        'report/vat_return_report.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
