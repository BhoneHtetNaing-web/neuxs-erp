from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNexusManufacturingRecord(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Record = self.env['nexus.manufacturing.record']

    def test_record_lifecycle(self):
        rec = self.Record.create({'title': 'Production Test Item'})
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_confirm()
        self.assertEqual(rec.state, 'confirmed')
        rec.action_done()
        self.assertEqual(rec.state, 'done')
