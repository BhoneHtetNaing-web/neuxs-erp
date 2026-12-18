from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNexusProjectRecord(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Record = self.env['nexus.project.record']

    def test_record_lifecycle(self):
        rec = self.Record.create({'title': 'Production Test Item'})
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_confirm()
        self.assertEqual(rec.state, 'confirmed')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_native_project_cost_tracking(self):
        project = self.env['project.project'].create({
            'name': 'Nexus Test Project',
            'nexus_cost_budget': 1000.0,
            'nexus_actual_cost': 250.0,
        })
        self.assertEqual(project.nexus_cost_budget, 1000.0)
        self.assertEqual(project.nexus_actual_cost, 250.0)
