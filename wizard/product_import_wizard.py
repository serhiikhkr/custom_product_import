import base64
import io
from openpyxl import load_workbook

from odoo import models, fields, _
from odoo.exceptions import UserError


class ProductImportWizard(models.TransientModel):
    """
    Wizard to handle the product import process from XLSX files.
    Supports dynamic attribute creation and record synchronization.
    """
    _name = "product.import.wizard"
    _description = "Import products from XLSX"

    file = fields.Binary(string="XLSX file", required=True)
    filename = fields.Char()

    def action_import(self):
        """
        Main entry point for the wizard.
        Decodes the uploaded file and iterates through rows for processing.
        """
        if not self.file:
            raise UserError(_("Upload XLSX file"))

        # Load workbook and select active sheet
        wb = load_workbook(io.BytesIO(base64.b64decode(self.file)))
        sheet = wb.active

        # Extract headers from the first row to map columns correctly
        headers = [c.value for c in sheet[1]]

        for row in sheet.iter_rows(min_row=2, values_only=True):
            # Transform row data into a dictionary for easier access by column name
            data = dict(zip(headers, row))
            self._import_row(data)

    def _import_row(self, data):
        """
        Processes a single row from the Excel file.
        Updates existing products or creates new ones based on the 'Артикул'.
        """
        ProductTemplate = self.env["product.template"]
        Uom = self.env["uom.uom"]

        # Search for an existing template by Internal Reference (Requirement: Update mechanism)
        template = ProductTemplate.search(
            [("default_code", "=", data["Артикул"])],
            limit=1,
        )

        # UoM matching logic: Manual setup is required for data integrity (Requirement: UX/Scaling)
        uom = Uom.search(
            [("name", "=", data["Одиниця вимірювання"])],
            limit=1,
        )

        if not uom:
            # We enforce manual UoM creation to ensure correct Categories and Factors
            raise UserError(
                _("Unit of Measure not found: %s")
                % data["Одиниця вимірювання"]
            )

        if not template:
            # Create a new product template if it doesn't exist
            template = ProductTemplate.create({
                "name": data["Товар"],
                "default_code": data["Артикул"],
                "brand": data["Бренд"],  # Custom field created in models/product_template.py
                "uom_id": uom.id,
                # "uom_po_id": uom.id,
                "list_price": data["Ціна за одиницю"],
            })
        else:
            # Requirement: Update existing records with new values from Excel
            template.write({
                "name": data["Товар"],
                "brand": data["Бренд"],
                "list_price": data["Ціна за одиницю"],
            })

        # Requirement: Link variants using the product.attribute model
        self._apply_variant(template, data["Варіант"])

    def _apply_variant(self, template, full_variant_string):
        """
        Parses variant strings and manages product attribute lines.
        Logic: Splits "Attribute: Value" to create Odoo variants dynamically.
        """
        if not full_variant_string or ":" not in full_variant_string:
            return

        # Parsing the string from the "Варіант" column
        attr_name, val_name = full_variant_string.split(":", 1)
        attr_name = attr_name.strip()
        val_name = val_name.strip()

        Attribute = self.env["product.attribute"]
        AttributeValue = self.env["product.attribute.value"]

        # Requirement: Dynamic creation of attributes if they don't exist
        attribute = Attribute.search([("name", "=", attr_name)], limit=1)
        if not attribute:
            attribute = Attribute.create({
                "name": attr_name,
                "create_variant": "always",
            })

        # Finding or creating the specific attribute value (e.g., 'пластик')
        value = AttributeValue.search([
            ("name", "=", val_name),
            ("attribute_id", "=", attribute.id),
        ], limit=1)
        if not value:
            value = AttributeValue.create({
                "name": val_name,
                "attribute_id": attribute.id,
            })

        # Managing attribute lines to trigger variant generation
        line = template.attribute_line_ids.filtered(
            lambda l: l.attribute_id == attribute
        )

        if not line:
            # Create new line for the attribute
            template.write({
                "attribute_line_ids": [(0, 0, {
                    "attribute_id": attribute.id,
                    "value_ids": [(6, 0, [value.id])],
                })]
            })
        else:
            # Add value to existing line if it's not already linked
            if value not in line.value_ids:
                line.write({
                    "value_ids": [(4, value.id)]
                })
