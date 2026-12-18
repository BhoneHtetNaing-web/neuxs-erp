from odoo import fields, models


class NexusManufacturingWizard(models.TransientModel):
    _name = 'nexus.manufacturing.wizard'
    _description = 'Nexus Manufacturing Batch Action Wizard'

    action_type = fields.Selection(
        [('confirm', 'Confirm Selected'), ('done', 'Mark Selected Done')],
        string='Action',
        required=True,
        default='confirm',
    )
    notes = fields.Text(string='Audit Remark')

    def action_execute(self):
        active_ids = self.env.context.get('active_ids', [])
        records = self.env['nexus.manufacturing.record'].browse(active_ids)
        for rec in records:
            if self.action_type == 'confirm' and rec.state == 'draft':
                rec.action_confirm()
            elif self.action_type == 'done' and rec.state == 'confirmed':
                rec.action_done()
        return {'type': 'ir.actions.act_window_close'}
