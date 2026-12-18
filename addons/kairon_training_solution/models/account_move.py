from odoo import api, fields, models


class AccountMove(models.Model):
    _inherit = "account.move"

    kairon_business_unit_id = fields.Many2one(
        comodel_name="kairon.business.unit",
        string="Business Unit",
        compute="_compute_kairon_from_origin",
        store=True,
        readonly=False,
        index=True,
    )
    kairon_program_id = fields.Many2one(
        comodel_name="kairon.training.program",
        string="Training / Solution Program",
        compute="_compute_kairon_from_origin",
        store=True,
        readonly=False,
        domain="[('business_unit_id', '=?', kairon_business_unit_id)]",
    )

    @api.depends("invoice_origin")
    def _compute_kairon_from_origin(self):
        SaleOrder = self.env["sale.order"]
        for move in self:
            if move.invoice_origin:
                so = SaleOrder.search([("name", "=", move.invoice_origin.split(",")[0].strip())], limit=1)
                if so:
                    if so.kairon_business_unit_id:
                        move.kairon_business_unit_id = so.kairon_business_unit_id
                    if so.kairon_program_id:
                        move.kairon_program_id = so.kairon_program_id
