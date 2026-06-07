from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Bulding(models.Model):
    _name = 'bulding'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'code'#  لاني ما عندي حقل اسمو name لو عندي ما بحتاج لي السطر دا عشان اظهر ك disphay name البظهر جنب الnew في الform لوعندي حقل الname اوتومتك بيظهر ك display name

    no=fields.Integer()
    code=fields.Char()
    description=fields.Text()
    active=fields.Boolean(default=True)#


###########################

