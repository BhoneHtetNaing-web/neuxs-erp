from odoo import fields, models


class ProjectProject(models.Model):
    _inherit = 'project.project'

    nexus_cost_budget = fields.Float(string='Cost Budget')
    nexus_actual_cost = fields.Float(string='Actual Cost')


class ProjectTask(models.Model):
    _inherit = 'project.task'

    nexus_planned_hours = fields.Float(string='Nexus Planned Hours')
    nexus_actual_hours = fields.Float(string='Nexus Actual Hours')
