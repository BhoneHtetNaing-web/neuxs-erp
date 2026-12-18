{
    "name": "KAIRON Business Unit Management",
    "version": "19.0.1.0.0",
    "category": "KAIRON/Organization",
    "summary": "Manage KAIRON business units",
    "description": """
        KAIRON Business Unit Management
        Manage corporate training, consulting and technology business units.
    """,
    "author": "KAIRON",
    "license": "LGPL-3",
    "depends": ["base", "mail"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "data/sequence.xml",
        "views/business_unit_views.xml",
        "views/business_unit_menus.xml"
    ],
    "application": True,
    "installable": True,
    "auto_install": False
}
