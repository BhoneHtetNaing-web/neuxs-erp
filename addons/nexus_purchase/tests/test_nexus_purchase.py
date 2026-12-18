from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNexusPurchaseRecord(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Record = self.env['nexus.purchase.record']

    def test_record_lifecycle(self):
        rec = self.Record.create({'title': 'Production Test Item'})
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_confirm()
        self.assertEqual(rec.state, 'confirmed')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_native_purchase_approval(self):
        partner = self.env['res.partner'].create({'name': 'Nexus Test Vendor', 'supplier_rank': 1})
        order = self.env['purchase.order'].create({
            'partner_id': partner.id,
            'nexus_vendor_reference': 'VEND-001',
        })
        order.action_nexus_submit_for_approval()
        self.assertEqual(order.nexus_approval_state, 'submitted')
        order.action_nexus_approve()
        self.assertEqual(order.nexus_approval_state, 'approved')
