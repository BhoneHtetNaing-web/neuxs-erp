from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNexusHrRecord(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Record = self.env['nexus.hr.record']

    def test_record_lifecycle(self):
        rec = self.Record.create({'title': 'Production Test Item'})
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_confirm()
        self.assertEqual(rec.state, 'confirmed')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_native_employee_fields(self):
        employee = self.env['hr.employee'].create({
            'name': 'Nexus Test Employee',
            'nexus_employee_code': 'EMP-001',
            'nexus_payroll_eligible': True,
        })
        self.assertEqual(employee.nexus_employee_code, 'EMP-001')
