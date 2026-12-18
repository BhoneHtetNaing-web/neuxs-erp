{
    'name': 'Nexus Website',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Website',
    'summary': 'Enterprise Nexus Website module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Website module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_sales', 'website'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_website_views.xml',
        'wizard/nexus_website_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_website_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
