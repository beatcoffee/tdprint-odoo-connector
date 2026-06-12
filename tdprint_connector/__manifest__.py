{
    "name": "TDPrint Connector for Odoo",
    "summary": "Industrial label printing and delivery documents from Odoo to TDPrint for macOS",
    "description": """
Connect Odoo with TDPrint for macOS to print industrial labels,
batch labels, delivery documents, barcodes, QR codes and traceability outputs
using real Odoo data.
    """,
    "version": "18.0.1.0.0",
    "category": "Inventory/Inventory",
    "author": "TDPrint",
    "website": "https://tdprint.app",
    "license": "LGPL-3",
    "depends": ["base", "stock", "product", "sale"],
    "data": [
        "security/ir.model.access.csv",
        "views/tdprint_config_views.xml",
        "views/stock_picking_views.xml",
        "views/product_template_views.xml"
    ],
    "images": [
        "static/description/screenshots/main_view.png",
        "static/description/screenshots/settings.png",
        "static/description/screenshots/picking_button.png",
        "static/description/screenshots/product_tdprint_tab.png"
    ],
    "installable": True,
    "application": False,
    "auto_install": False,
    "price": 0.00,
    "currency": "EUR"
}