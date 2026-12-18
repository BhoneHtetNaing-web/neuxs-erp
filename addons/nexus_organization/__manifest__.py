{
    'name': 'Nexus Organization',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Organization',
    'summary': 'Enterprise Nexus Organization module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Organization module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_core'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_organization_views.xml',
        'wizard/nexus_organization_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_organization_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
