# -*- coding: utf-8 -*-
{
    
    'name': "Flower Shop",
    'version': '1.0',
    'depends': ['base', 'product', 'sale', 'stock', 'website_sale'],
    'author': "Huda Yaqub",
    'category': 'Shop',
    'summary': ' Flower Shop Management',
    'description': """
Full-featured Flower Shop app:
- Manage flowers and watering
- Integrate with products and sale orders
- Assign gardeners with permissions
- Website display for flowers
- Track weather in warehouses
""",
    'data': [
        'views/flower_shop_views.xml',
        'views/flower_shop_product_views.xml',
        'views/flower_shop_stock_lot_views.xml',
        'views/flower_shop_water_views.xml',
        'views/stock_warehouse_weather_views.xml',
        'views/flower_shop_sale_order_line_views.xml',
        'views/flower_shop_web_templates.xml',

        # Data
        'data/config_parameter.xml',
        'data/ir_action_data.xml',
        'data/order_paperformat.xml',
        'data/scheduled_action.xml',

        # Reports
        'reports/sales_order_report.xml',
    ],
    "installable": True,
    "application": True,
    "auto_install": False,
     "images": ["static/description/shop.png"],
}
