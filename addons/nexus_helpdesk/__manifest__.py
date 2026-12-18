{
    'name': 'Nexus Helpdesk',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Nexus Helpdesk',
    'summary': 'Enterprise Nexus Helpdesk module for NEXUS-ERP-19',
    'description': '''
        Production-ready Nexus Helpdesk module for NEXUS-ERP-19 architecture.
    ''',
    'author': 'NEXUS ERP Team',
    'website': 'https://nexus-erp.example.com',
    'license': 'LGPL-3',
    'depends': ['nexus_crm', 'nexus_project'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_helpdesk_views.xml',
        'wizard/nexus_helpdesk_wizard_views.xml',
        'views/menu_views.xml',
        'report/nexus_helpdesk_report.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'auto_install': False,
}
