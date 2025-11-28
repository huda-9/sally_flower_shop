from odoo import models, fields, api

class FlowerShop(models.Model):
    _name = 'flower.shop'
    _description = 'Flower Shop'
    
    common_name = fields.Char(string='Common Name', required=True)
    scientific_name = fields.Char(string='Scientific Name')
    season_start = fields.Date(string='Season Start')
    season_end = fields.Date(string='Season End')
    watering_frequency = fields.Integer(string='Watering Frequency (days)')
    watering_amount = fields.Float(string='Watering Amount (ml)')