{
    'name': 'Kenya - Bank and M-Pesa Statements',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Import M-Pesa business statements (CSV, Excel) without duplicates, matched to open invoices by '
               'their Paybill account, and the statements of the Kenyan banks',
    'description': """
Import the M-Pesa statement downloaded from the M-Pesa business (organisation) portal, in CSV or Excel, as it comes:
the table is found below the rows about the organisation, only the completed transactions are taken, the charges
stay lines of their own, the M-Pesa receipt number makes each transaction unique so that importing the same or an
overlapping statement again skips the transactions already imported, and the account number typed by the customer
(Paybill A/C No.) and the other party are put on the line so that the bank reconciliation proposes the open invoice
with that number.

The Excel and CSV statements of the Kenyan banks (KCB, Equity, Co-operative Bank, NCBA, Stanbic and the others whose
tables have the usual column names) are read the same way when they show the bank or Kenyan shillings.

Installed by itself with the bank statement import on a database with a Kenyan company. Built on the bank table
reader of the statement import. The layouts are not confirmed by samples published by Safaricom or the banks yet.
    """,
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'license': 'LGPL-3',
    'support': 'odoomates@gmail.com',
    'countries': ['ke'],
    'depends': ['om_account_bank_statement_import', 'l10n_ke'],
    'data': [
        'views/account_statement_import_views.xml',
    ],
    'auto_install': ['om_account_bank_statement_import', 'l10n_ke'],
    'images': ['static/description/banner.gif'],
}
