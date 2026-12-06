from playwright.sync_api import Page,expect

URL = "http://127.0.0.1:5000"


def test_add_supplier_valid(page: Page):
    name = "Test Supplier (valid)" 
    email = "supplier@example.com"

    page.goto(URL + "/ui/suppliers")

    page.get_by_label("Name", exact=True).fill(name)
    page.get_by_label("Contact Email").fill(email)
    page.get_by_role("button", name="Add Supplier").click()

    row = page.get_by_role("row").filter(has_text=name)

    expect(row).to_be_visible()
    expect(row.get_by_role("cell", name=name, exact=True)).to_be_visible()
    expect(row.get_by_role("cell", name=email, exact=True)).to_be_visible()
    

    row.get_by_role("button", name="Delete").click()
    expect(row).to_have_count(0)

def test_add_supplier_invalid_email(page: Page):
    name = "Test Supplier (invalid)"
    email = "invalid-email/example.com"

    page.goto(URL + "/ui/suppliers")

    initial_rows = page.get_by_role("row").count()

    page.get_by_label("Name", exact=True).fill(name)

    email_field = page.get_by_label("Contact Email")
    email_field.fill(email)

    page.get_by_role("button", name="Add Supplier").click()

    assert email_field.evaluate("(element) => element.validity.typeMismatch")

    expect(email_field).to_have_value(email)

    page.reload()

    expect(page.get_by_role("row")).to_have_count(initial_rows)
    expect(page.get_by_role("row").filter(has_text=name)).to_have_count(0)
