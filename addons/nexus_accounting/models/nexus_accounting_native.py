from odoo import fields, models


class AccountMove(models.Model):
    _inherit = 'account.move'

    nexus_reconciliation_status = fields.Selection([
        ('not_required', 'Not Required'),
        ('pending', 'Pending'),
        ('partial', 'Partially Reconciled'),
        ('reconciled', 'Reconciled'),
    ], string='Nexus Reconciliation Status', default='pending')
    nexus_document_reference = fields.Char(string='External Document Reference')

    def action_nexus_mark_reconciled(self):
        for move in self:
            if move.state == 'posted':
                move.nexus_reconciliation_status = 'reconciled'
