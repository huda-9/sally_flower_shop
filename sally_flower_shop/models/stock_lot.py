from odoo import models, fields, api
from datetime import date

class StockLot(models.Model):
    _inherit = 'stock.lot'

    water_ids = fields.One2many('flower.shop.water', 'lot_id')
    is_flower = fields.Boolean("Is Flower", related='product_id.is_flower')

    def action_water_flower(self):
        for record in self:
            if record.is_flower:
                if record.water_ids:
                    last_watered = record.water_ids[0].watering_date
                    freq = record.product_id.flower_id.watering_frequency
                    if (date.today() - last_watered).days < freq:
                        continue
                self.env['flower.shop.water'].create({
                    'watering_date': date.today(),
                    'lot_id': record.id
                })

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            product = self.env['product.product'].browse(vals["product_id"])
            if product.sequence_id:
                vals['name'] = product.product_tmpl_id.sequence_id.next_by_id()
        return super().create(vals_list)
