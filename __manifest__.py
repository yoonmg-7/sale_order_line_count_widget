# -*- coding: utf-8 -*-
{
    'name': 'Sale Order Line Count',
    'version': '0.1',
    'summary': 'Show Order Line Count & Total Quantity in Sale Order tree view with custom widget',
    'description': """
        Custom widget that shows order line count and total quantity in Sale Order tree view.
    """,
    'author': 'SME Intellect Co. Ltd',
    'website': 'https://www.smeintellect.com/',
    'category': 'Sales',
    'depends': ['web','sale'],
    'data': [
        'views/sale_order_views.xml',
    ],
    'assets': {
        'web.assets_backend': [
            'sale_order_line_count/static/src/js/order_line_count.js',
            'sale_order_line_count/static/src/xml/order_line_count_templates.xml',
        ],
    },
    'license': 'LGPL-3',
    'installable': True,
    'application': False,
}
