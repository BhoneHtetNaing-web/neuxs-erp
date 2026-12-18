from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestNexusQualityMaintenance(TransactionCase):

    def test_quality_and_maintenance_lifecycle(self):
        product = self.env['product.product'].create({
            'name': 'Quality Test Product',
        })
        inspection = self.env['nexus.quality.inspection'].create({
            'product_id': product.id,
        })
        self.assertNotEqual(inspection.name, 'New')
        inspection.action_pass()
        self.assertEqual(inspection.result, 'pass')

        equipment = self.env['nexus.equipment'].create({
            'name': 'Test Machine',
            'equipment_code': 'MACHINE-TEST-001',
        })
        maintenance = self.env['nexus.preventive.maintenance'].create({
            'equipment_id': equipment.id,
            'scheduled_date': '2026-12-20',
        })
        maintenance.action_start()
        self.assertEqual(equipment.state, 'maintenance')
        maintenance.action_complete()
        self.assertEqual(equipment.state, 'operational')
