{
    'name': 'Nexus Compliance',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Compliance',
    'summary': 'Enterprise Nexus Compliance module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Compliance module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_accounting', 'nexus_hr'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_compliance_views.xml',
        'wizard/nexus_compliance_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_compliance_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': False,
    'auto_install': False,
}
