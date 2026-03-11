import pytest
from pages.FlightSearchingPage import FlightsPage

@pytest.mark.parametrize("from_city,to_city", [
    ("Dubai", "London"),
    ("Mumbai", "Delhi")
])
def test_one_way_search(driver, from_city, to_city):
    fp = FlightsPage(driver)
    fp.enter_departure(from_city)
    fp.enter_arrival(to_city)
    fp.click_search()

    assert "flights" in driver.current_url