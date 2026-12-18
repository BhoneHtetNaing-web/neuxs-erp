from odoo import api, fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    kairon_business_unit_id = fields.Many2one(
        comodel_name="kairon.business.unit",
        string="Business Unit",
        tracking=True,
    )
    kairon_program_id = fields.Many2one(
        comodel_name="kairon.training.program",
        string="Training / Solution Program",
        domain="[('business_unit_id', '=?', kairon_business_unit_id)]",
        tracking=True,
    )

    @api.onchange("kairon_program_id")
    def _onchange_kairon_program_id(self):
        if self.kairon_program_id:
            if self.kairon_program_id.business_unit_id:
                self.kairon_business_unit_id = self.kairon_program_id.business_unit_id
            kit = self.kairon_program_id.kit_product_id
            if kit and not any(line.product_id == kit for line in self.order_line):
                self.order_line = [(0, 0, {
                    "product_id": kit.id,
                    "product_uom_qty": 1.0,
                })]
