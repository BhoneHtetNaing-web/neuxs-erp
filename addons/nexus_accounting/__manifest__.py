{
    'name': 'Nexus Accounting',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Accounting',
    'summary': 'Enterprise Nexus Accounting module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Accounting module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_inventory', 'account'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_accounting_views.xml',
        'wizard/nexus_accounting_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_accounting_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
