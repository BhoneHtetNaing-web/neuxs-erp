from odoo import api, fields, models, _
from odoo.exceptions import ValidationError


class NexusQualityInspection(models.Model):
    _name = 'nexus.quality.inspection'
    _description = 'Nexus Quality Inspection'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc, id desc'

    name = fields.Char(default=lambda self: _('New'), readonly=True, copy=False)
    product_id = fields.Many2one('product.product', string='Product', required=True)
    production_id = fields.Many2one('mrp.production', string='Manufacturing Order')
    lot_id = fields.Many2one('stock.lot', string='Lot / Serial')
    inspector_id = fields.Many2one(
        'res.users', string='Inspector',
        default=lambda self: self.env.user,
        required=True,
    )
    inspected_on = fields.Datetime(
        string='Inspected On',
        default=fields.Datetime.now,
        tracking=True,
    )
    result = fields.Selection([
        ('pending', 'Pending'),
        ('pass', 'Pass'),
        ('fail', 'Fail'),
    ], default='pending', required=True, tracking=True)
    notes = fields.Text(string='Inspection Notes')
    company_id = fields.Many2one(
        'res.company', default=lambda self: self.env.company,
        required=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'nexus.quality.inspection'
                ) or _('New')
        return super().create(vals_list)

    def action_pass(self):
        self.write({'result': 'pass'})

    def action_fail(self):
        self.write({'result': 'fail'})


class NexusQualityAlert(models.Model):
    _name = 'nexus.quality.alert'
    _description = 'Nexus Quality Alert'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(default=lambda self: _('New'), readonly=True, copy=False)
    title = fields.Char(required=True, tracking=True)
    product_id = fields.Many2one('product.product', string='Affected Product')
    inspection_id = fields.Many2one('nexus.quality.inspection', string='Inspection')
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ('3', 'Critical'),
    ], default='1', required=True)
    state = fields.Selection([
        ('new', 'New'),
        ('investigating', 'Investigating'),
        ('resolved', 'Resolved'),
    ], default='new', required=True, tracking=True)
    description = fields.Html(string='Description')
    responsible_id = fields.Many2one(
        'res.users', string='Responsible',
        default=lambda self: self.env.user,
    )
    company_id = fields.Many2one(
        'res.company', default=lambda self: self.env.company,
        required=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'nexus.quality.alert'
                ) or _('New')
        return super().create(vals_list)

    def action_investigate(self):
        self.write({'state': 'investigating'})

    def action_resolve(self):
        self.write({'state': 'resolved'})


class NexusEquipment(models.Model):
    _name = 'nexus.equipment'
    _description = 'Nexus Equipment'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(required=True, tracking=True)
    equipment_code = fields.Char(required=True, copy=False)
    serial_no = fields.Char(string='Serial Number')
    location = fields.Char(string='Location')
    responsible_id = fields.Many2one('res.users', string='Responsible')
    active = fields.Boolean(default=True)
    state = fields.Selection([
        ('operational', 'Operational'),
        ('maintenance', 'In Maintenance'),
        ('offline', 'Offline'),
    ], default='operational', required=True, tracking=True)
    company_id = fields.Many2one(
        'res.company', default=lambda self: self.env.company,
        required=True,
    )

    _sql_constraints = [
        ('equipment_code_unique', 'unique(equipment_code)', 'Equipment code must be unique.')
    ]


class NexusPreventiveMaintenance(models.Model):
    _name = 'nexus.preventive.maintenance'
    _description = 'Nexus Preventive Maintenance'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(default=lambda self: _('New'), readonly=True, copy=False)
    equipment_id = fields.Many2one(
        'nexus.equipment', string='Equipment', required=True,
    )
    scheduled_date = fields.Date(required=True)
    assigned_id = fields.Many2one(
        'res.users', string='Assigned To',
        default=lambda self: self.env.user,
    )
    frequency_days = fields.Integer(string='Frequency (Days)', default=30)
    state = fields.Selection([
        ('scheduled', 'Scheduled'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ], default='scheduled', required=True, tracking=True)
    work_notes = fields.Text(string='Work Notes')
    company_id = fields.Many2one(
        'res.company', default=lambda self: self.env.company,
        required=True,
    )

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', _('New')) == _('New'):
                vals['name'] = self.env['ir.sequence'].next_by_code(
                    'nexus.preventive.maintenance'
                ) or _('New')
        return super().create(vals_list)

    def action_start(self):
        self.write({'state': 'in_progress'})
        self.mapped('equipment_id').write({'state': 'maintenance'})

    def action_complete(self):
        self.write({'state': 'completed'})
        self.mapped('equipment_id').write({'state': 'operational'})
