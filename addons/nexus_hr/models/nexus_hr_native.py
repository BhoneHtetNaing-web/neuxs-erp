from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    nexus_employee_code = fields.Char(string='Nexus Employee Code', copy=False)
    nexus_emergency_contact = fields.Char(string='Emergency Contact')
    nexus_payroll_eligible = fields.Boolean(string='Payroll Eligible', default=True)
