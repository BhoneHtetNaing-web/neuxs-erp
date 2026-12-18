{
    'name': 'Nexus Hr',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Hr',
    'summary': 'Enterprise Nexus Hr module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Hr module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_organization', 'hr'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_hr_views.xml',
        'wizard/nexus_hr_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_hr_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
