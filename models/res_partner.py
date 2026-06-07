from odoo import models, fields, api

class ResPartner(models.Model):
    _inherit = 'res.partner'
    property_id=fields.Many2one('property')
    price = fields.Float(related='property_id.selling_price')
    # ممكن اجيب حقل السعر من مديول البروبرتي بالطريقة التحت دي وممكن بي الريليتد
   # price= fields.Float(compute='_compute_price',store=1) اذا جعلت الحقل يتخزن في قاعدة البيانات يجب قبل كتابه الداله اكتب @api depends عشان اغير لي قيمة الحقل كل ما غير البروبرتي ايدي
  #@api.depends('property_id')
   # def _compute_price(self):
    #    for rec in self:
     #       rec.price = rec.property_id.selling_price
