# 📦 Python Inventory Management System

> **Project #1 - Master's in Generative AI Engineering and Development**  
> Complete CRUD system with JSON persistence and robust validations

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Status](https://img.shields.io/badge/Status-Completed-success.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

---

## 🎯 Description

Inventory management system developed as the **first project of the Master's in Generative AI Engineering and Development**. Implements complete CRUD operations (Create, Read, Update, Delete) with JSON data persistence, robust validations, and comprehensive error handling.

**Academic objective:** Evaluate fundamental Python knowledge and ability to develop a complete functional system.

---

## ✨ Features

- ✅ **Add products** with predefined categories
- ✅ **Delete products** by unique ID
- ✅ **Search products** by name (partial search, case-insensitive)
- ✅ **Filter by category** to retrieve specific products
- ✅ **Update products** (individual or multiple fields)
- ✅ **Product statistics** by category
- ✅ **Automatic persistence** in JSON format
- ✅ **Input data validations**
- ✅ **Robust error handling**

---

## 🏗️ Project Structure
```
python-inventory-system/
├── inventory.py         # Main API with 6 CRUD functions
├── utils.py             # Utilities (load/save/validations)
├── main.py              # Interactive demonstration script
├── requirements.txt     # Project dependencies
└── data/
   └── inventario.json   # Persistent data storage
```

---

## 🚀 Installation

### Requirements
- Python 3.8 or higher
- No external dependencies required (standard library only)

### Clone the repository
```bash
git clone https://github.com/ajoill/python-inventory-system.git
cd python-inventory-system
```

### Run demo
```bash
python main.py
```

---

## 💻 Usage

### Import functions
```python
from inventory import (
    add_product,
    delete_product,
    search_product,
    search_category,
    get_categories,
    update_product
)
```

### Quick examples
```python
# Add products
id1 = add_product("Electronics", "HP Laptop", 799.99)
id2 = add_product("Clothing", "Nike T-Shirt", 25.50)

# Search products
results = search_product("laptop")
# [{"product_id": "prod_0001", "name": "HP Laptop", ...}]

# Update price only
update_product(id1, price=699.99)

# Get summary
categories = get_categories()
# {"Electronics": 1, "Clothing": 1, "Food": 0, ...}

# Delete product
delete_product(id2)
```

---

## 📚 Main Functions

### \dd_product(category, name, price)\
Adds a new product to the inventory with auto-generated unique ID.

**Returns:** \str\ - Created product ID

---

### \delete_product(product_id)\
Removes a product from the inventory by its ID.

**Returns:** \ool\ - True if successfully deleted

---

### \search_product(name)\
Searches for products by name (partial search, case-insensitive).

**Returns:** \list\ - List of matching products

---

### \search_category(category)\
Retrieves all products from a specific category.

**Returns:** \list\ - List of products in the category

---

### \get_categories()\
Returns product statistics by category.

**Returns:** \dict\ - {category: product_count}

---

### \update_product(product_id, category=None, name=None, price=None)\
Updates specific fields of an existing product.

**Returns:** \ool\ - True if successfully updated

---

## 🎓 Concepts Applied

- **Data structures:** Lists, dictionaries, comprehensions
- **Data persistence:** JSON file reading/writing
- **Validations:** Data types, ranges, predefined categories
- **Modularity:** Separation of responsibilities across modules
- **Best practices:** Docstrings, error handling, clean code

---

## 🛠️ Technologies

- **Python 3.8+**
- **JSON** for data persistence
- **Standard modules:** json, os, datetime

---

## 🚧 Potential Future Improvements

- [ ] GUI with Tkinter
- [ ] Export to CSV/Excel
- [ ] Search by price range
- [ ] Migration to SQLite database
- [ ] REST API with Flask
- [ ] Unit tests with pytest
- [ ] AI integration for inventory prediction

---

## 📝 Reflection

> This was my first complete project as part of the Master's in Generative AI. It helped me consolidate Python fundamentals and understand the importance of modular architecture, robust validations, and clear documentation.

---

## 📄 License

MIT License - See [LICENSE](LICENSE) file for details

---

## 👤 Author

**AlbertJodar**
- 🎓 Master's in Generative AI Engineering and Development
- 💼 Senior VFX Artist @ Scopely
- 🐙 GitHub: [@ajoill](https://github.com/ajoill)

---

<div align="center">

**Developed as part of the initial project for the Master's in Generative AI**

Made with ❤️ and ☕

</div>
