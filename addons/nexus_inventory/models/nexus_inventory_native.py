from odoo import fields, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    nexus_handover_note = fields.Text(string='Handover Note')
    nexus_barcode_required = fields.Boolean(string='Barcode Verification Required', default=True)
    nexus_last_scanned = fields.Char(string='Last Scanned Barcode')


class StockMove(models.Model):
    _inherit = 'stock.move'

    nexus_barcode = fields.Char(string='Scanned Barcode')
