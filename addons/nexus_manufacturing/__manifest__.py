{
    'name': 'Nexus Manufacturing',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Manufacturing',
    'summary': 'Enterprise Nexus Manufacturing module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Manufacturing module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_inventory', 'mrp'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_manufacturing_views.xml',
        'wizard/nexus_manufacturing_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_manufacturing_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
