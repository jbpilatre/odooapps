{
    'name': 'Chile - Financial Statements and Balance de 8 Columnas',
    'version': '20.0.1.0.0',
    'category': 'Accounting/Localizations',
    'summary': 'Balance de 8 columnas (balance tributario) and the IFRS statements (Estado de situación financiera, '
               'Estado de resultados) for Chilean companies, with drill-down, PDF and Excel',
    'description': 'The working balance of 8 columns Chilean accountants and the SII ask for, in its customary '
                   'layout: sums (débitos, créditos), balances (deudor, acreedor), inventory (activo, pasivo) and '
                   'result (pérdidas, ganancias) of every account, with the result of the period on the side that '
                   'balances each pair of columns; and the IFRS financial statements for Chilean companies under '
                   'IFRS or IFRS for SMEs (Estado de situación financiera, Estado de resultados, flujos de efectivo, '
                   'cambios en el patrimonio): every account of the Chilean chart of accounts of Odoo placed on its '
                   'line (the VAT credit and debit, the PPM and the first category tax as current tax), the mapping '
                   'editable per company. Built on the dynamic reports and the IFRS statements of Odoo Mates.',
    'author': 'Odoo Mates',
    'maintainer': 'Odoo Mates',
    'support': 'odoomates@gmail.com',
    'license': 'LGPL-3',
    'images': ['static/description/banner.gif'],
    'countries': ['cl'],
    'depends': ['l10n_cl', 'om_dynamic_reports', 'om_account_ifrs'],
    'data': [
        'views/menu.xml',
    ],
    'installable': True,
    'application': False,
}
