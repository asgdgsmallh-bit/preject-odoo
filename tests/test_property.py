from odoo import fields
from odoo.tests.common import TransactionCase


class TestProperty(TransactionCase):
    def setUp(self, *args, **kwargs):
        super(TestProperty, self).setUp()
        self.property_01_record = self.env['property'].create({
            'ref': 'PRT1000',
            'name': 'Property 100',
            'description': 'Property 100 description',
            'postcode':'1017',
            'date_availability': fields.Date.today(),
            'bedrooms': 10,
            'expected_price': 10000,
        })


    def test_01_property_values(self):
        property_id = self.property_01_record #السطر دا عشان اصل لي الrecorde الانا انشىتو فوق  عشان اعمل بي الاختيار

        self.assertRecordValues(property_id, {
            'ref': 'PRT1000',
            'name': 'Property 100',
            'description': 'Property 100 description',
            'postcode': '1017',
            'date_availability': fields.Date.today(),
            'bedrooms': 10,
            'expected_price': 10000,
        })