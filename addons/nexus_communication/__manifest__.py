{
    'name': 'Nexus Communication',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Communication',
    'summary': 'Enterprise Nexus Communication module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Communication module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_core', 'mail'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_communication_views.xml',
        'wizard/nexus_communication_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_communication_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
