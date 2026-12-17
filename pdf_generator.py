from playwright.sync_api import sync_playwright


BASE_URL = "http://127.0.0.1:5000"


def save_page_as_pdf(url, output_path):
    with sync_playwright() as p:

        browser = p.chromium.launch(headless=True)

        page = browser.new_page()

        page.goto(
            url,
            wait_until="networkidle"
        )

        page.pdf(
            path=output_path,
            format="A4",
            print_background=True,
            margin={
                "top": "10mm",
                "bottom": "10mm",
                "left": "10mm",
                "right": "10mm"
            }
        )

        browser.close()


def generate_telugu_pdf(
    filename,
    complaint_id
):
    save_page_as_pdf(
        f"{BASE_URL}/view_telugu/{complaint_id}",
        filename
    )


def generate_english_pdf(
    filename,
    complaint_id
):
    save_page_as_pdf(
        f"{BASE_URL}/view_english/{complaint_id}",
        filename
    )