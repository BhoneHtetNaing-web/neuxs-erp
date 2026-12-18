from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    nexus_approval_state = fields.Selection([
        ('draft', 'Not Submitted'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Nexus Approval Status', default='draft', copy=False)
    nexus_requested_delivery_date = fields.Date(string='Requested Delivery Date')
    nexus_customer_reference = fields.Char(string='Customer Reference')

    def action_nexus_submit_for_approval(self):
        self.write({'nexus_approval_state': 'submitted'})

    def action_nexus_approve(self):
        self.write({'nexus_approval_state': 'approved'})

    def action_nexus_reject(self):
        self.write({'nexus_approval_state': 'rejected'})
