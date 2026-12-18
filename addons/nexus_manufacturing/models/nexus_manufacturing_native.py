from odoo import fields, models


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    nexus_quality_status = fields.Selection([
        ('pending', 'Pending'),
        ('in_review', 'In Review'),
        ('passed', 'Passed'),
        ('failed', 'Failed'),
    ], string='Quality Status', default='pending')
    nexus_batch_reference = fields.Char(string='Batch Reference')
