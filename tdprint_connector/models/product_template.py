from odoo import models, fields


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    tdprint_label_template = fields.Char(
        string='TDPrint Label Template',
        help='Template name to use in TDPrint for this product'
    )

    tdprint_auto_print_enabled = fields.Boolean(
        string='TDPrint Auto Print',
        default=False,
        help='Enable automatic printing with TDPrint for this product'
    )