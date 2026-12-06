from uuid import uuid4
from playwright.sync_api import Page, expect

BASE_URL = "http://127.0.0.1:5000"


# Test 1: Successful product creation
def test_add_product_success(page: Page):
    sku = f"E2E-{uuid4().hex[:8]}"

    page.goto(f"{BASE_URL}/ui/products")

    page.get_by_label("Name", exact=True).fill("Keyboard")
    page.get_by_label("SKU").fill(sku)
    page.get_by_label("Unit Price").fill("49.99")
    page.get_by_label("Quantity on Hand").fill("10")

    page.get_by_role("button", name="Add Product").click()

    # Verify the product appears in the inventory table
    row = page.get_by_role("row").filter(has_text=sku)

    expect(row).to_be_visible()
    expect(row.locator("td").nth(1)).to_have_text("Keyboard")
    expect(row.locator("td").nth(2)).to_have_text(sku)
    expect(row.locator("td").nth(3)).to_have_text("49.99")
    expect(row.locator("td").nth(4)).to_have_text("10")


# Test 2: Invalid stock transaction with zero quantity
def test_zero_quantity_transaction(page: Page):
    sku = f"E2E-{uuid4().hex[:8]}"

    # Create independent test data
    page.goto(f"{BASE_URL}/ui/products")

    page.get_by_label("Name", exact=True).fill("Mouse")
    page.get_by_label("SKU").fill(sku)
    page.get_by_label("Unit Price").fill("20")
    page.get_by_label("Quantity on Hand").fill("10")

    page.get_by_role("button", name="Add Product").click()

    row = page.get_by_role("row").filter(has_text=sku)
    product_id = row.locator("td").first.inner_text()

    # Navigate to the transactions page
    page.goto(f"{BASE_URL}/ui/transactions")

    transaction_rows = page.locator("table tr")
    initial_count = transaction_rows.count()

    page.get_by_label("Product ID").fill(product_id)
    #page.get_by_label("Type", exact=True).select_option("OUT")
    page.locator('select[name="type"]').select_option("OUT")

    quantity = page.get_by_label("Quantity", exact=True)
    quantity.fill("0")

    page.get_by_role("button", name="Record").click()

    # Verify browser rejects zero quantity
    assert quantity.evaluate(
        "element => element.validity.rangeUnderflow"
    )

    # Verify the invalid transaction was not recorded
    page.reload()
    expect(transaction_rows).to_have_count(initial_count)

    # Verify product stock remains unchanged
    page.goto(f"{BASE_URL}/ui/products")

    row = page.get_by_role("row").filter(has_text=sku)
    expect(row.locator("td").nth(4)).to_have_text("10")