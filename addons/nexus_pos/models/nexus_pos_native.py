from odoo import fields, models


class PosOrder(models.Model):
    _inherit = 'pos.order'

    nexus_receipt_required = fields.Boolean(string='Receipt Required', default=True)
    nexus_external_reference = fields.Char(string='External Transaction Reference')
