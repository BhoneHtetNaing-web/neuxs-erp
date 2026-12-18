{
    'name': 'Nexus Analytics',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Analytics',
    'summary': 'Enterprise Nexus Analytics module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Analytics module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_accounting', 'nexus_sales'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_analytics_views.xml',
        'wizard/nexus_analytics_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_analytics_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
