{
    'name': 'Nexus Purchase',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Purchase',
    'summary': 'Enterprise Nexus Purchase module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Purchase module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_organization', 'purchase'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_purchase_views.xml',
        'wizard/nexus_purchase_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_purchase_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
