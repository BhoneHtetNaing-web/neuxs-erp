from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError


class KaironBusinessUnit(models.Model):
    _name = "kairon.business.unit"
    _description = "KAIRON Business Unit"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "sequence, name"

    _rec_name = "name"
    _check_company_auto = True

    sequence = fields.Integer(default=10)

    name = fields.Char(
        string="Business Unit Name",
        required=True,
        tracking=True,
        index=True,
    )

    code = fields.Char(
        string="Unit Code",
        required=True,
        copy=False,
        readonly=True,
        default="/",
        tracking=True,
        index=True,
    )

    unit_type = fields.Selection(
        [
            ("training", "Corporate Training"),
            ("consulting", "Business Consulting"),
            ("technology", "Technology Solutions"),
            ("automation", "AI & Automation"),
            ("other", "Other"),
        ],
        string="Business Type",
        required=True,
        default="training",
        tracking=True,
    )

    manager_id = fields.Many2one(
        "res.users",
        string="Unit Manager",
        tracking=True,
        check_company=True,
    )

    company_id = fields.Many2one(
        "res.company",
        string="Company",
        required=True,
        default=lambda self: self.env.company,
        index=True,
    )

    start_date = fields.Date(
        string="Start Date",
        default=fields.Date.context_today,
        tracking=True,
    )

    description = fields.Text(string="Description")

    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("active", "Active"),
            ("suspended", "Suspended"),
            ("closed", "Closed"),
        ],
        string="Status",
        default="draft",
        required=True,
        tracking=True,
        index=True,
    )

    active = fields.Boolean(default=True)

    _sql_constraints = [
        (
            "kairon_business_unit_code_company_unique",
            "unique(code, company_id)",
            "The Business Unit Code must be unique per company.",
        ),
    ]

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get("code") or vals.get("code") == "/":
                vals["code"] = (
                    self.env["ir.sequence"].next_by_code(
                        "kairon.business.unit"
                    ) or "/"
                )
        return super().create(vals_list)

    def action_activate(self):
        for record in self:
            if record.state == "closed":
                raise UserError(_("A closed business unit cannot be activated."))
            record.state = "active"
        return True

    def action_suspend(self):
        for record in self:
            if record.state != "active":
                raise UserError(_("Only active units can be suspended."))
            record.state = "suspended"
        return True

    def action_close(self):
        for record in self:
            if record.state == "closed":
                continue
            record.state = "closed"
        return True

    def action_reset_to_draft(self):
        for record in self:
            if record.state == "active":
                raise UserError(
                    _("Deactivate or suspend the unit before resetting it.")
                )
            record.state = "draft"
        return True

    @api.constrains("name")
    def _check_name(self):
        for record in self:
            if record.name and not record.name.strip():
                raise ValidationError(_("Business Unit Name cannot be empty."))
