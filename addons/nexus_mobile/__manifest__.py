{
    'name': 'Nexus Mobile',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Mobile',
    'summary': 'Enterprise Nexus Mobile module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Mobile module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_api'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_mobile_views.xml',
        'wizard/nexus_mobile_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_mobile_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
