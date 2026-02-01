from odoo import models, fields


class ProductTemplate(models.Model):
    """
    Extends the base product.template model to include custom business fields.
    """
    _inherit = "product.template"

    # This field stores the brand information for products and variants.
    brand = fields.Char(string="Бренд")
