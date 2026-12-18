from odoo import fields, models, _
from odoo.exceptions import ValidationError


class CrmLead(models.Model):
    _inherit = 'crm.lead'

    nexus_next_action = fields.Char(string='Next Follow-up Action')
    nexus_followup_date = fields.Date(string='Follow-up Date')
    nexus_followed_up = fields.Boolean(string='Followed Up', default=False)
    nexus_pipeline_priority = fields.Selection([
        ('low', 'Low'),
        ('normal', 'Normal'),
        ('high', 'High'),
        ('urgent', 'Urgent'),
    ], string='Nexus Pipeline Priority', default='normal')

    def action_nexus_mark_followed_up(self):
        for lead in self:
            lead.nexus_followed_up = True
            lead.nexus_followup_date = fields.Date.context_today(lead)

    def action_nexus_create_quotation(self):
        self.ensure_one()
        if not self.partner_id:
            raise ValidationError(_('A customer must be selected before creating a quotation.'))
        order = self.env['sale.order'].create({
            'partner_id': self.partner_id.id,
            'origin': self.name,
            'nexus_customer_reference': self.name,
        })
        return {
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order',
            'res_id': order.id,
            'view_mode': 'form',
            'target': 'current',
        }
