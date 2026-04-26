import pytest
import re
from playwright.sync_api import expect
from urllib.parse import quote

from conftest import search_news, go_to_news, highlight
from data import (
    PARTIAL_TEXT,
    PARTIAL_TEXT_UPDATED,
    PARTIAL_TEXT_UPPER_CASE,
    PARTIAL_TEXT_CAPITALIZED,
)


@pytest.mark.xfail(reason="Defecto: la pagina no tiene indicador de carga")
def test_paso_1_indicador_carga(browser_context):
    page = browser_context
    go_to_news(page)

    # ingresamos la cadena parcial en la barra de busqueda
    page.get_by_placeholder("Buscar por título de la noticia...").fill(PARTIAL_TEXT)

    # buscamos el indicador de carga de la pagina
    loading_indicator = page.locator(".loading")

    # verificamos que sea visible
    expect(loading_indicator).to_be_visible()

    # verificamos que se esconda
    expect(loading_indicator).to_be_hidden()


def test_paso_2_coincidencia_pacial_y_URL(browser_context):
    page = browser_context
    search_news(page, PARTIAL_TEXT)

    # verifica que el texto parcial se muestre en la url
    expect(page).to_have_url(re.compile(f".*search={PARTIAL_TEXT}.*", re.IGNORECASE))
    # verifica que el texto parcial se mantenga en la barra de busqueda
    expect(page.get_by_placeholder("Buscar por título de la noticia...")).to_have_value(
        PARTIAL_TEXT
    )
    # verifica que la noticia aparezca el los resultados
    span = page.locator("td div span").filter(
        has_text=re.compile(PARTIAL_TEXT, re.IGNORECASE)
    )
    expect(span).to_be_visible()
    highlight(page, span)

def test_paso_3_actualizacion_tiempo_real(browser_context):
    page = browser_context

    # variable necesaria para vericar que la pagina no se recargue
    page.evaluate("window.__no_reload = true")
    
    search_news(page, PARTIAL_TEXT_UPDATED)
    
    # verifica que texto parcial actualizado se muestre en la url
    expect(page).to_have_url(
        re.compile(f".*search={quote(PARTIAL_TEXT_UPDATED)}.*", re.IGNORECASE)
    )
    # verifica que el texto parcial en mayusculas se mantenga en la barra de busqueda
    expect(page.get_by_placeholder("Buscar por título de la noticia...")).to_have_value(
        PARTIAL_TEXT_UPDATED
    )
    span = page.locator("td div span").filter(
        has_text=re.compile(PARTIAL_TEXT, re.IGNORECASE)
    )
    highlight(page, span)

    # verificamos que la pagina no se haya recargado usando la variable previamente insertada
    no_reload = page.evaluate("window.__no_reload")
    assert no_reload == True, "La página se recargo"

def test_paso_4_insensibilidad_mayusculas(browser_context):
    page = browser_context    

    search_news(page, PARTIAL_TEXT_UPPER_CASE)

    # verifica que texto parcial en mayusculas se muestre en la url
    expect(page).to_have_url(
        re.compile(f".*search={quote(PARTIAL_TEXT_UPPER_CASE)}.*", re.IGNORECASE)
    )

    # verifica que el texto parcial en mayusculas se mantenga en la barra de busqueda
    expect(page.get_by_placeholder("Buscar por título de la noticia...")).to_have_value(
        PARTIAL_TEXT_UPPER_CASE
    )

    # verifica que la noticia aparezca el los resultados
    span = page.locator("td div span").filter(
        has_text=re.compile(PARTIAL_TEXT_UPPER_CASE.capitalize())
    )
    expect(span).to_be_visible()
    highlight(page, span)

    #! Verificacion Capitalizacion
    search_news(page, PARTIAL_TEXT_CAPITALIZED)

    # verifica que texto parcial capitalizado se muestre en la url
    expect(page).to_have_url(
        re.compile(f".*search={quote(PARTIAL_TEXT_CAPITALIZED)}.*", re.IGNORECASE)
    )

    # verifica que texto parcial capitalizado se mantenga en la barra de busqueda
    expect(page.get_by_placeholder("Buscar por título de la noticia...")).to_have_value(
        PARTIAL_TEXT_CAPITALIZED
    )

    # verifica que la noticia aparezca el los resultados
    span = page.locator("td div span").filter(
        has_text=re.compile(PARTIAL_TEXT, re.IGNORECASE)
    )
    expect(span).to_be_visible()
    highlight(page, span)

