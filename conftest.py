import pytest
from playwright.sync_api import Page, sync_playwright
from urllib.parse import quote

from data import LOGIN_URL, EMAIL, PASSWORD


@pytest.fixture(scope="module")
def browser_context():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # viaja al Login
        page.goto(LOGIN_URL)

        # Llenar el formulario de login e iniciar sesion
        page.get_by_placeholder("ejemplo@correo.com").fill(EMAIL)
        page.get_by_placeholder("••••••••").fill(PASSWORD)
        page.get_by_role("button", name="Iniciar sesión").click()
        
        # Carga la pagina
        page.wait_for_url("**/admin**")

        #comparte el mismo page para todos los test
        yield page

        browser.close()

def go_to_news(page):
    page.click("#app > header > div > div > nav > a:nth-child(1)")
    page.wait_for_url("**/news**")

def search_news(page, partial_coincidence: str):
    page.get_by_placeholder("Buscar por título de la noticia...").fill(partial_coincidence)
    page.get_by_text("buscar").click()
    page.wait_for_url(f"**/news?**search={quote(partial_coincidence)}**")

def highlight(page, locator, duration=3000):
    page.add_style_tag(content="""
        .pw-highlight {
            outline: 3px solid red !important;
            outline-offset: 3px !important;
            animation: blink 1s step-start infinite;
        }
        @keyframes blink {
            50% { outline-color: transparent; }
        }
    """)
    locator.scroll_into_view_if_needed()
    locator.evaluate("el => el.classList.add('pw-highlight')")
    page.wait_for_timeout(duration)
    locator.evaluate("el => el.classList.remove('pw-highlight')")