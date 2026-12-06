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
python -m pytest --ignore=tests/e2e -v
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
---

## Assignment 4 - End-to-End Testing and Docker

### Prerequisites

- Python 3.10 or later
- pip
- Docker Desktop or Docker Engine
- Playwright with Chromium

### Install Dependencies

From the `inventory-management` directory:

```bash
pip install -r requirements.txt
python -m playwright install chromium
```

### Run E2E Tests Locally

Start the Flask application in one terminal:

```bash
python run.py
```

In a separate terminal, run:

```bash
python -m pytest tests/e2e -v --headed
```

### Build the Docker Image

```bash
docker build -t cisc327-a4 .
```

### Run the Docker Container

Stop the local Flask server before starting the container.

```bash
docker run --rm --name cisc327-a4-container -p 5000:5000 cisc327-a4
```

The application exposes port 5000 and can be accessed at:

http://127.0.0.1:5000/

### Run E2E Tests Against Docker

With the Docker container running, execute the same Playwright tests from a separate terminal:

```bash
python -m pytest tests/e2e -v --headed
```

Both local and containerized versions run the same E2E tests

### Data Persistence 

The application uses in memory storage when containerized, data does not persist after the container is stopped
### Stop the Docker Container

```bash
docker stop cisc327-a4-container
```

### Docker Hub

The published Docker image supports both AMD64 and ARM64 architectures.

Repository: https://hub.docker.com/r/kunii06/cisc327-a4

To download the published image:

```bash
docker pull kunii06/cisc327-a4:latest
```

To run the published image:

```bash
docker run --rm -p 5000:5000 kunii06/cisc327-a4:latest
```

### Data Persistence

The application uses in-memory storage. All product, supplier, and transaction data is lost when the application or Docker container stops or restarts. No external database or persistent volume is required.

### Troubleshooting

If port 5000 is already in use, stop the local Flask server before starting Docker. On macOS, AirPlay Receiver may also occupy port 5000 and may need to be temporarily disabled.

To identify processes using port 5000:

```bash
lsof -nP -iTCP:5000 -sTCP:LISTEN
```

