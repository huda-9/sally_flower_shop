from odoo import models, fields

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    is_flower = fields.Boolean(string='Is a Flower')
    flower_id = fields.Many2one('flower.shop', string="Flower Type")
    sequence_id = fields.Many2one('ir.sequence', string="Flower Sequence")
    gardeners_ids = fields.Many2many('res.users')
    needs_watering = fields.Boolean(default=False)

    def name_get(self):
        return [(p.id, "{} ({})".format(p.flower_id.scientific_name, p.flower_id.common_name))
                if p.flower_id else (p.id, p.name) for p in self]
