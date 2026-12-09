{
    'name': 'Chile - Purchase and Sales Register (RCV)',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Import the purchase and sales registers (RCV) downloaded from the SII and reconcile them with the '
               'posted documents: issuer RUT, document type and folio as the key, amounts checked, states, 8-day '
               'acceptance deadline, purchase type for the F29 and boleta summaries',
    'description': 'Import the CSV files of the Registro de Compras y Ventas downloaded from the SII site (purchases '
                   'by state: registered, pending, claimed, not included; sales with the monthly boleta summaries) '
                   'and reconcile each document with the posted invoices and bills of Odoo on the key issuer RUT, '
                   'document type and folio; the net, exempt, VAT and total amounts are compared as a check and a '
                   'difference is flagged; documents only in the SII register or only in the books are listed. For '
                   'the pending purchases, the deadline to accept or claim (8 days from the reception by the SII) '
                   'with a warning when it is near or passed. The purchase type of the register (business, fixed '
                   'asset, common-use VAT, non-recoverable VAT, supermarket) is kept and used by the F29 module when '
                   'installed; the SII reception date is written on the matched documents. The document fields the '
                   'reconciliation expects are those of Odoo Community (document type, folio, RUT, dates, amounts) '
                   'plus the SII reception date.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['cl'],
    'depends': ['l10n_cl'],
    'data': [
        'security/ir.access.csv',
        'views/rcv_line_views.xml',
        'views/account_move_views.xml',
        'wizard/rcv_import_views.xml',
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
