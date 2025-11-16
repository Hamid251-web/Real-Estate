from odoo import models ,fields

class Property(models.Model):
     _name='property.property'
     Name=fields.Char()
     postCode=fields.Char()
     description=fields.Text()
     date_avilable=fields.Date()
     sealing_price=fields.Float()
     expted_price=fields.Float()
     bedrom= fields.Integer()
     living_area= fields.Integer() 
     feeds  =fields.Integer()
     grach =fields.Boolean() 
     garden_area =fields.Integer()
     garden_dir =fields.Selection([
        ['north','North'],
        ['east','East'],
        ['west','West'],
        ['south','South'],
    ],default='north')
  





     