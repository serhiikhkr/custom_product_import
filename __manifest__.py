{
    "name": "Product XLSX Import",
    "version": "19.0.1.0.0",
    "summary": "Import products and variants from XLSX file",
    "description": """
Import products and product variants from XLSX file.

Features:
- One row = one product variant
- Automatic creation of attributes and values
- Update existing products on re-import
- Designed for scalability
""",
    "author": "Your Name",
    "website": "https://github.com/yourname/product_xlsx_import",
    "category": "Inventory/Inventory",
    "depends": [
        "product",
        "sale"
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/product_import_wizard_view.xml",
        "views/product_import_menu.xml"
    ],
    "license": "LGPL-3",
    "installable": True,
    "application": False,
}