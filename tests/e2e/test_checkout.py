from playwright.sync_api import Page, expect, sync_playwright


BASE_URL = "http://localhost:8000/app"


def _click_when_visible(page: Page, test_id: str) -> None:
    locator = page.get_by_test_id(test_id)
    expect(locator).to_be_visible(timeout=10_000)
    locator.click()


def test_checkout_e2e() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Evita travamento por alert após "Adicionar item"
        page.on("dialog", lambda dialog: dialog.accept())

        page.goto(BASE_URL, wait_until="domcontentloaded")

        add_item_button = page.get_by_test_id("add-item-mouse")
        expect(add_item_button).to_be_visible(timeout=10_000)
        expect(add_item_button).to_have_text("Adicionar Mouse Gamer (R$ 150,00)")

        _click_when_visible(page, "add-item-mouse")

        cart_details = page.get_by_test_id("cart-details")
        expect(cart_details).to_be_visible(timeout=10_000)
        expect(cart_details).to_contain_text("Mouse Gamer", timeout=10_000)
        expect(cart_details).to_contain_text('"quantity": 1', timeout=10_000)

        finalize_button = page.get_by_test_id("finalize-purchase")
        expect(finalize_button).to_be_visible(timeout=10_000)
        expect(finalize_button).to_have_text("Finalizar Compra")

        _click_when_visible(page, "finalize-purchase")

        checkout_status = page.get_by_test_id("checkout-status")
        expect(checkout_status).to_be_visible(timeout=10_000)
        expect(checkout_status).to_contain_text("Compra Finalizada!", timeout=10_000)

        context.close()
        browser.close()
