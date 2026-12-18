from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNexusAccountingRecord(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Record = self.env['nexus.accounting.record']

    def test_record_lifecycle(self):
        rec = self.Record.create({'title': 'Production Test Item'})
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_confirm()
        self.assertEqual(rec.state, 'confirmed')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_native_move_reconciliation_status(self):
        move = self.env['account.move'].create({
            'move_type': 'entry',
            'nexus_document_reference': 'DOC-001',
        })
        self.assertEqual(move.nexus_document_reference, 'DOC-001')
        self.assertEqual(move.nexus_reconciliation_status, 'pending')
