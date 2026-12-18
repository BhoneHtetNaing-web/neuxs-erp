{
    'name': 'Nexus Documents',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Documents',
    'summary': 'Enterprise Nexus Documents module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Documents module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_core'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_documents_views.xml',
        'wizard/nexus_documents_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_documents_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
