{
    'name': 'Nexus Crm',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Crm',
    'summary': 'Enterprise Nexus Crm module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Crm module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_organization', 'crm'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_crm_views.xml',
        'wizard/nexus_crm_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_crm_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
