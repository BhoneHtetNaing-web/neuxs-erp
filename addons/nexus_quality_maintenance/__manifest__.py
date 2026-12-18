{
    'name': 'Nexus Quality and Maintenance',
    'version': '19.0.1.0.0',
    'category': 'Nexus ERP/Quality and Maintenance',
    'summary': 'Quality inspections, quality alerts, equipment, and preventive maintenance',
    'author': 'NEXUS ERP Team',
    'license': 'LGPL-3',
    'depends': ['nexus_inventory', 'nexus_manufacturing'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'data/sequence_data.xml',
        'views/nexus_quality_maintenance_views.xml',
        'views/menu_views.xml',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
}
