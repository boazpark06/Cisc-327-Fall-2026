# Inventory Management System (IMS)

A small Flask REST API for tracking products, suppliers, and stock transactions.
Data is stored **in memory** (plain Python objects, no database) and is reset
every time the app restarts — this project is meant to run before you've
covered databases.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

The API runs at `http://127.0.0.1:5000`.

## Web UI

Open `http://127.0.0.1:5000/` in a browser for a basic HTML front end (plain
forms and tables, no JavaScript) to add/delete products and suppliers, and
record stock transactions:

| Page | Path |
|---|---|
| Home | `/` |
| Products | `/ui/products` |
| Suppliers | `/ui/suppliers` |
| Transactions | `/ui/transactions` |

This UI is separate from the JSON API below — it's there so you can see the
app working without a REST client, and calls the same in-memory store.

## Entities

- **Product**: `id, name, sku, unit_price, quantity_on_hand`
- **Supplier**: `id, name, contact_email`
- **Transaction**: `id, product_id, supplier_id, type (IN/OUT), quantity, transaction_date`

## JSON API Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/products` | List all products |
| GET | `/products?name=<name> ` | Search products by name, supports partial matching |
| GET | `/products?sku=<sku>` | Search products by SKU (exact match, case insensitive) |
| POST | `/products` | Create a product |
| GET | `/products/<id>` | Get one product |
| PUT | `/products/<id>` | Update a product |
| DELETE | `/products/<id>` | Delete a product |
| GET | `/products/<id>/stock-level` | Current quantity on hand |
| GET | `/suppliers` | List all suppliers |
| POST | `/suppliers` | Create a supplier |
| GET | `/suppliers/<id>` | Get one supplier |
| PUT | `/suppliers/<id>` | Update a supplier |
| DELETE | `/suppliers/<id>` | Delete a supplier |
| POST | `/transactions` | Record a stock movement (`product_id`, `type`: IN/OUT, `quantity`, optional `supplier_id`) |
| GET | `/transactions?product_id=&supplier_id=` | Look up transactions |
| PUT | `/purchase-orders/<id>/receive` | Mark an order as received, record an incoming transaction, and increase product stock by the ordered quantity |

## Tests

```bash
pytest
```

### Prerequisites

Python 3.11
pip
Docker Engine
Playwright with Chromium


### Docker Build

```bash
docker build -t cisc327-a4 .
```

### Docker Run

```bash
docker run --rm -p 5000:5000 cisc327-a4
```

The app exposes port 5000, and the app can be accessed at http://127.0.0.1:5000 in a browser

### Docker Stop

Press Ctrl+C in the terminal running the container or use the following command: 

```bash
docker stop <container_id>
```

### End-to-End Testing

Ensure dependencies are installed.

Start the app locally or in a docker container, then in a separate terminal run:

```bash
python -m pytest tests/e2e -v --headed
```

Both local and containerized versions run the same E2E tests

### Data Persistence 

The application uses in memory storage when containerized, data does not persist after the container is stopped
