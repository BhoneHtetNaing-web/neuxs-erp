{
    'name': 'Nexus Automation',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Automation',
    'summary': 'Enterprise Nexus Automation module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Automation module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_core', 'base_automation'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_automation_views.xml',
        'wizard/nexus_automation_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_automation_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
