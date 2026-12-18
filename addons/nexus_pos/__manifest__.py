{
    'name': 'Nexus Pos',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Pos',
    'summary': 'Enterprise Nexus Pos module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Pos module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_inventory', 'nexus_accounting', 'point_of_sale'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_pos_views.xml',
        'wizard/nexus_pos_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_pos_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
