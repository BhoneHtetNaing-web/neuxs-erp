{
    'name': 'Nexus Inventory',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Inventory',
    'summary': 'Enterprise Nexus Inventory module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Inventory module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_purchase', 'nexus_sales', 'stock'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_inventory_views.xml',
        'wizard/nexus_inventory_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_inventory_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
