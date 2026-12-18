from odoo import api, fields, models
from odoo.exceptions import UserError


class KaironTrainingProgram(models.Model):
    _name = "kairon.training.program"
    _description = "KAIRON Training & Solution Program"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "id desc"

    name = fields.Char(string="Program / Solution Name", required=True, tracking=True)
    code = fields.Char(string="Program Code", copy=False, readonly=True, default="New")
    business_unit_id = fields.Many2one(
        comodel_name="kairon.business.unit",
        string="Business Unit",
        required=True,
        tracking=True,
    )
    unit_type = fields.Selection(
        related="business_unit_id.unit_type",
        string="Business Type",
        store=True,
        readonly=True,
    )
    delivery_mode = fields.Selection(
        selection=[
            ("onsite", "On-site"),
            ("online", "Online"),
            ("hybrid", "Hybrid"),
        ],
        string="Delivery Mode",
        default="onsite",
        required=True,
        tracking=True,
    )
    duration_days = fields.Float(string="Duration (Days)", default=1.0)
    base_price = fields.Monetary(string="Base Fee", currency_field="currency_id", tracking=True)
    company_id = fields.Many2one(
        comodel_name="res.company",
        string="Company",
        default=lambda self: self.env.company,
        required=True,
    )
    currency_id = fields.Many2one(
        comodel_name="res.currency",
        related="company_id.currency_id",
        readonly=True,
    )
    state = fields.Selection(
        selection=[
            ("draft", "Draft"),
            ("open", "Open"),
            ("completed", "Completed"),
            ("cancelled", "Cancelled"),
        ],
        string="Status",
        default="draft",
        required=True,
        tracking=True,
    )
    notes = fields.Html(string="Outline & Notes")

    # Ecosystem Integrations (Inventory, Manufacturing, POS)
    kit_product_id = fields.Many2one(
        comodel_name="product.product",
        string="Training Kit Product",
        tracking=True,
    )
    bom_id = fields.Many2one(
        comodel_name="mrp.bom",
        string="Kit Bill of Materials",
        tracking=True,
    )
    pos_config_id = fields.Many2one(
        comodel_name="pos.config",
        string="Workshop POS Counter",
        tracking=True,
    )
    kit_qty_available = fields.Float(
        string="Kits On Hand",
        compute="_compute_kit_qty_available",
    )
    sale_order_count = fields.Integer(
        string="Sales Orders",
        compute="_compute_sale_order_count",
    )

    @api.depends("kit_product_id", "kit_product_id.qty_available")
    def _compute_kit_qty_available(self):
        for rec in self:
            rec.kit_qty_available = rec.kit_product_id.qty_available if rec.kit_product_id else 0.0

    def _compute_sale_order_count(self):
        SaleOrder = self.env["sale.order"]
        for rec in self:
            rec.sale_order_count = SaleOrder.search_count([("kairon_program_id", "=", rec.id)])

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get("code", "New") == "New":
                vals["code"] = self.env["ir.sequence"].next_by_code("kairon.business.unit") or "KTP-00001"
        return super().create(vals_list)

    def action_open(self):
        self.write({"state": "open"})

    def action_complete(self):
        self.write({"state": "completed"})

    def action_cancel(self):
        self.write({"state": "cancelled"})

    def action_draft(self):
        self.write({"state": "draft"})

    def action_create_kit_mo(self):
        self.ensure_one()
        if not self.kit_product_id:
            raise UserError("Please select a Training Kit Product first.")
        mo_vals = {
            "product_id": self.kit_product_id.id,
            "product_qty": 5.0,
            "product_uom_id": self.kit_product_id.uom_id.id,
            "origin": self.code or self.name,
        }
        if self.bom_id:
            mo_vals["bom_id"] = self.bom_id.id
        mo = self.env["mrp.production"].create(mo_vals)
        return {
            "type": "ir.actions.act_window",
            "name": "Kit Manufacturing Order",
            "res_model": "mrp.production",
            "res_id": mo.id,
            "view_mode": "form",
            "target": "current",
        }

    def action_view_sale_orders(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": "Program Sales Orders",
            "res_model": "sale.order",
            "view_mode": "list,form",
            "domain": [("kairon_program_id", "=", self.id)],
            "context": {
                "default_kairon_business_unit_id": self.business_unit_id.id,
                "default_kairon_program_id": self.id,
            },
        }
