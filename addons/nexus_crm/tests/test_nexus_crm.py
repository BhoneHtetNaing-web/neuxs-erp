from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNexusCrmRecord(TransactionCase):

    def setUp(self):
        super().setUp()
        self.Record = self.env['nexus.crm.record']

    def test_record_lifecycle(self):
        rec = self.Record.create({'title': 'Production Test Item'})
        self.assertNotEqual(rec.name, 'New')
        self.assertEqual(rec.state, 'draft')
        rec.action_confirm()
        self.assertEqual(rec.state, 'confirmed')
        rec.action_done()
        self.assertEqual(rec.state, 'done')

    def test_native_lead_followup_and_quotation(self):
        partner = self.env['res.partner'].create({'name': 'Nexus CRM Customer'})
        lead = self.env['crm.lead'].create({
            'name': 'Test Opportunity',
            'type': 'opportunity',
            'partner_id': partner.id,
            'nexus_next_action': 'Send proposal',
        })
        lead.action_nexus_mark_followed_up()
        self.assertTrue(lead.nexus_followed_up)
        action = lead.action_nexus_create_quotation()
        self.assertEqual(action['res_model'], 'sale.order')
