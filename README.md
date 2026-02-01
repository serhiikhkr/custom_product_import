# 📦 Custom Product Import Wizard for Odoo 19

![Odoo](https://img.shields.io/badge/Odoo-19.0-714B67?style=for-the-badge&logo=odoo)


A robust and flexible Odoo module designed to streamline the product catalog population process from Excel data.

---

## 🎯 Project Overview
This module was developed as a technical assessment to demonstrate proficiency in Odoo's framework, specifically focusing on data processing, model inheritance, and user experience.

### Key Requirements Addressed:
* **Variant Support**: Handling multiple variants per product using Odoo's attribute system.
* **Data Synchronization**: Updating existing records based on unique identifiers.
* **Extended Schema**: Custom fields integration (Brand).
* **High Performance**: Optimized for fast import speeds.

---

## ✨ Features

### 🔹 Intelligent Product Variant Parsing
The wizard automatically parses the **"Варіант"** column using a `Key: Value` logic (e.g., *Material: Plastic*). It dynamically creates:
1.  **Product Attributes** (`product.attribute`)
2.  **Attribute Values** (`product.attribute.value`)
3.  **Attribute Lines** on the template, which Odoo uses to generate variants.

### 🔹 Smart Update Mechanism
If an **Internal Reference** (SKU/Артикул) already exists, the system updates the current record instead of creating a duplicate. This allows for easy bulk price or description updates.

### 🔹 Manual UoM Guardrail
> [!IMPORTANT]
> To maintain accounting accuracy, **Units of Measure (UoM)** are matched by name but **not created automatically**. This ensures that units like "см" are correctly mapped to their respective categories (Length) with proper conversion factors.

---

## 🛠 Technical Stack & Structure

### Module Architecture:
* **Models**: Extended `product.template` to include the `brand` field.
* **Wizards**: A transient model `product.import.wizard` that processes `.xlsx` files using the `openpyxl` or `pandas` library.
* **Views**:
    * Inherited Product Form to display the **Brand** field.
    * Wizard view located at `Sales -> Products -> Import Products`.

---

## ⚙️ Installation & Usage

1.  **Clone the repository** into your Odoo `addons` folder.
2.  **Install dependencies**: Ensure `openpyxl` is installed in your python environment.
3.  **Activate the module** in Odoo Apps (search for `custom_product_import`).
4.  **Configure Odoo**: Enable **Variants** and **Units of Measure** in Settings.
5.  **Run Import**:
    * Go to **Sales** menu.
    * Select **Products** -> **Import Products**.
    * Upload your `.xlsx` file and click **Import**.

---

## 📊 Sample Excel Format
| Артикул | Товар | Бренд | Варіант | Одиниця вимірювання | Ціна за одиницю |
|:--- |:--- |:--- |:--- |:--- |:--- |
| INF00448 | Кросівки | КомфортПлюс | Матеріал: пластик | пара | 2718.68 |

---