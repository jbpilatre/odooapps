{
    'name': 'Qatar - Bank Statement Import',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Import the Excel and CSV statements of QNB, Commercial Bank, Doha Bank, QIB, Dukhan Bank and '
               'other Qatari banks',
    'description': """
Import the statements downloaded from the online banking of the Qatari banks, in Excel (.xls, .xlsx), CSV or text,
as they come: QNB, Commercial Bank, Doha Bank, Qatar Islamic Bank, Dukhan Bank and the other banks whose tables
have the usual column names, in English or in Arabic.

The columns are read by their names, the table is found below the rows about the account, the summary below it is
left out, debits and credits or amounts with Dr/Cr are signed, the Qatari IBAN or the account number of the file
picks the journal (also when the bank masks it), the opening and closing balances are taken from the file and
checked, and the transactions already imported are skipped.

Installed by itself with the bank statement import on a database with a Qatari company. Built on the bank table
reader of the statement import and the GCC - Bank Statement Import Base module: this module adds the Qatari banks.
The layouts of the banks are not confirmed by statement samples yet: send us a sample if your file is not read.
    """,
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'license': 'LGPL-3',
    'support': 'odoomates@gmail.com',
    'countries': ['qa'],
    'depends': ['om_account_bank_statement_import', 'l10n_qa', 'om_l10n_gcc_bank_statement'],
    'data': [
        'views/account_statement_import_views.xml',
    ],
    'auto_install': ['om_account_bank_statement_import', 'l10n_qa'],
    'images': ['static/description/banner.gif'],
}
