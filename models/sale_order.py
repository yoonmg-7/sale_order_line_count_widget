# -*- coding: utf-8 -*-
from odoo import fields, models, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    order_line_count = fields.Integer(
        string='Order Line Count',
        compute='_compute_line_count',
        store=True
    )
    num_qty = fields.Integer(
        string='Number Of Quantity',
        compute='_compute_line_count',
        store=True
    )

    @api.depends('order_line.product_uom_qty')
    def _compute_line_count(self):
        for rec in self:
            rec.order_line_count = len(rec.order_line)
            rec.num_qty = sum(rec.order_line.mapped('product_uom_qty'))
