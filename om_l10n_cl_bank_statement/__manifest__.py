{
    'name': 'Chile - Bank Statement Import',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Import the Excel cartola of Banco BICE and the Excel or CSV statements of other Chilean banks, '
               'without a file map',
    'description': """
Import the statements downloaded from the online banking of the Chilean banks as they come, without a file map:
the Excel cartola of Banco BICE (cuentas corrientes), and the Excel or CSV statements of the other Chilean banks
whose tables have the usual Spanish column names (Fecha, Descripción, Cargos, Abonos, Saldo).

The table is found below the rows about the account, the summary of the period below it is left out (its opening
and closing balances are taken and checked, and its totals of debits and credits must agree with the lines),
dates written 20261209 or 09-12-2026 and amounts written 1.250.000 are read, the account number of the file picks
the journal, the transactions already imported are skipped, and the other party, the account and the reference of
transfers, supplier payments, card payments, social security payments and bank fees are read from the description.

Installed by itself with the bank statement import on a database with a Chilean company. Built on the bank table
reader of the statement import. Banco de Chile, BancoEstado, Santander and BCI are planned: they wait for sample
statements.
    """,
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'license': 'LGPL-3',
    'support': 'odoomates@gmail.com',
    'countries': ['cl'],
    'depends': ['om_account_bank_statement_import', 'l10n_cl'],
    'data': [
        'views/account_statement_import_views.xml',
    ],
    'auto_install': ['om_account_bank_statement_import', 'l10n_cl'],
    'images': ['static/description/banner.gif'],
}
