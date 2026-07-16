from odoo import models, fields, api
from odoo.exceptions import ValidationError
from datetime import timedelta
import requests


class Property(models.Model):
    _name = 'property'
    _description = 'Property'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    ref = fields.Char( default='New', readonly=True)
    name = fields.Char(string="Name", required=True, default='New')

    description = fields.Text()
    create_time = fields.Datetime(default=fields.Datetime.now())
    next_time = fields.Datetime(compute='_compute_next_time')
    postcode = fields.Char(required=True)
    date_availability = fields.Date()
    expected_selling_date = fields.Date()
    is_late = fields.Boolean()
    expected_price = fields.Float()
    selling_price = fields.Float()
    diff = fields.Float(compute='_compute_diff', store=True, readonly=False)
    bedrooms = fields.Integer()
    living_area = fields.Integer()
    facades = fields.Integer()
    garage = fields.Boolean(groups="app_two.property_manger_group")  # يعني الfield دا ما يظهر الا لي الgroup دا اي مستخدم مياخد الgroup دا اقدر اشوف الfield دا
    garden = fields.Boolean()
    garden_area = fields.Integer()
    garden_orientation = fields.Selection([
        ('north', 'North'),
        ('south', 'South'),
        ('east', 'East'),
        ('west ', 'West'),
    ], default='north')
    owner_id = fields.Many2one('owner')
    owner_phone = fields.Char(related='owner_id.phone', readonly=0)  # related يعني انو هذا الحقل بتجي قيمتو من قيمة التلفون الموجود في مديول المالك
    owner_address = fields.Char(related='owner_id.address', readonly=0)
    tag_ids = fields.Many2many('tag')
    state = fields.Selection([
        ('draft', 'Draft'),
        ('pending', 'Pending'),
        ('sold', 'Sold'),
        ('closed', 'Closed'),
    ], default='draft')
    active = fields.Boolean(default=True)
    _sql_constraints = [
        ('unique_name', 'unique("name")', 'This name is exist!')
    ]
    line_ids = fields.One2many('property.line', 'property_id')

    @api.constrains('bedrooms')
    def _check_bedrooms_greater_zero(self):
        for rec in self:
            if rec.bedrooms == 0:
                raise ValidationError('Please add valid number of bedrooms !')

    #####draft state #######
    def action_draft(self):
        for rec in self:
            rec.create_history_record(rec.state,
                                      'draft')  # هنا ناديت الداله البتحفظ لي الstate القديمه والstate الجديده في مديول الproperty.history
            rec.state = 'draft'  # السطر دا بعمل نفس عمل الدالهwrite  ممكن نستبدلو بي دالة ال write

    ########################
    #####pending state #######
    def action_pending(self):
        for rec in self:
            rec.create_history_record(rec.state, 'pending')
            rec.state = 'pending'

    ########################

    #####sold state #######
    def action_sold(self):
        for rec in self:
            rec.create_history_record(rec.state, 'sold')
            rec.write({  # الدالة writs تستخدم لل update
                'state': 'sold'
            })

    ###########################
    ########closed state########
    def action_closed(self):
        for rec in self:
            rec.create_history_record(rec.state, 'closed')
            rec.state = 'closed'

    #############################

    ########Automated action########
    def check_expected_selling_date(self):
        property_ids = self.search([])
        print(property_ids)
        for rec in property_ids:
            if rec.expected_selling_date and rec.expected_selling_date < fields.date.today():
                rec.is_late = True

    ##############env Method###############

    def action(self):

        print(self.env['property'].search(['|', ('name', '=', 'property5'), ('postcode', '=', '2134')]))

    ##############################################
    ######################sequence############################ لمن انشئ ريكورد جديد واجي احفظ sequence يعني هو بنشئ الcreate عشان انا بضيف التسلسل بعد احفظ عشان كدا استخدمنا داله ال
    @api.model
    def create(self, vals):
        res = super(Property, self).create(vals)
        if res.ref == 'New':
            res.ref = self.env['ir.sequence'].next_by_code('property_three_seq')  # دي بتجيب لي الsequence العلهو الدور
            return res

    ###############wizard ##############################

    def action_open_change_state(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_two.change_state_wizard_action')
        action['context'] = {'default_property_id': self.id}
        return action

    #############################################################
    ####create Method#####
    @api.model_create_multi
    def create(self, vals):
        res = super(Property, self).create(vals)
        return res

    #### Read Method #####
    @api.model
    def _search(self, domain, offset=0, limit=None, order=None, access_rights_uid=None):
        res = super(Property, self)._search(domain, offset=0, limit=None, order=None, access_rights_uid=None)
        return res

    ####Update Method#####
    def write(self, vals):
        res = super(Property, self).write(vals)
        return res

    ####Delete Method#####
    def unlink(self):
        res = super(Property, self).unlink()
        return res

    ##########compute feild ######### فيلد البتحسب اوتومتك من فيلدين تانيات
    @api.depends('expected_price', 'selling_price',
                 'owner_id.phone')  # تى لوغيرت قيمة التلفون حق المالك وهي في مديول تاني ح يقرا التغيير
    def _compute_diff(self):
        for rec in self:
                rec.diff = rec.expected_price - rec.selling_price

    ##############################################################
    @api.onchange('expected_price')  # بتقر الفيلدات الموجودة في الform viewفقط يعني لو ما زي الdepends بتقرا من الريليشنشب اي مديول تاني مرتبط بالمديول دا(يعني لو حصل تغيير في الفيلد الممرر لي الداله دي اعمل كذا)
    def _onchange_expected_price(self):
        for rec in self:
            return {
                'warning': {'title': 'waring', 'message': 'negative value!', 'type': 'notification'},
            }

    ###########################_compute_next_time###################################
    ############دي داله عمله انها بتزيد حقل ال  create_time 6 ساعات وتخت قيمتو في الحقل الاسموnext_time##########
    @api.depends('create_time')
    def _compute_next_time(self):
        for rec in self:
            if rec.create_time:
                rec.next_time = rec.create_time + timedelta(hours=6)
            else:
                rec.next_time = False

    ##########################################################

    ##################################################################
    ############################ create property history ###########################################
    ###### الداله دي عمله انو اذا المستخدم غير الstate تظهر في المديول حق الhistory انو الstate اتغيرت غيرة المستخدم الid حقو كذا و ,الproperty id كذا الغيرو الstate حقتو و الstate القديمه كانت كذا والstate الجديدة كذا######
    def create_history_record(self, old_state, new_state, reason=""):
        for rec in self:
            rec.env['property.history'].create({
                'user_id': rec.env.uid,
                'property_id': rec.id,
                'code': rec.postcode,
                'old_state': old_state,
                'new_state': new_state,
                'reason': reason or "",
                'line_ids': [(0, 0, {'description': line.description, 'area': line.area}) for line in rec.line_ids],

            })

    ################## smart button ###############################
    ###دي الداله البتشغل لي الزر بتاع الowner بتخليني لمن ادوس على زر الowner بتجيب لي الform حقت الowner للpropertyالانا واقف فيها
    def action_open_related_owner(self):
        action = self.env['ir.actions.actions']._for_xml_id('app_two.owner_action')
        view_id = self.env.ref('app_two.owner_view_form').id
        action['res_id'] = self.owner_id.id
        action['views'] = [[view_id, 'form']]
        return action


################################################
    def get_properties(self):
        payload = dict()
        try:
            response = requests.get('http://127.0.0.1:8069/v1/properties', data=payload)
            if response.status_code == 200:
             # payload = response.json()
               print("successful")
            else:
                print("failed")
        except Exception as error:
            raise ValidationError(str(error))



######################################################################
###################generating Excel Reports###########################تقرر
    def property_xlsx_report(self):
        return {
                'type': 'ir.actions.act_url',
                'url': f'/property/excel/report/{self.env.context.get("active_ids")}',
                'target': 'new'
            }


######################################################################
class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property Line'
    property_id = fields.Many2one('property')
    area = fields.Float()
    description = fields.Char()
