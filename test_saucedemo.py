from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"

def login(driver, username="standard_user"):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()

def wait_for_products(driver):
    WebDriverWait(driver, 12).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
    )

def test_valid_login_opens_products(driver):
    login(driver)
    wait_for_products(driver)
    assert driver.find_element(By.CLASS_NAME, "title").text == "Products"

def test_invalid_login_shows_error(driver):
    driver.get(BASE_URL)
    driver.find_element(By.ID, "user-name").send_keys("invalid_user")
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()
    error = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert "do not match" in error.text.lower()

def test_locked_out_user_cannot_login(driver):
    login(driver, "locked_out_user")
    error = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert "locked out" in error.text.lower()

def test_products_page_displays_six_items(driver):
    login(driver)
    wait_for_products(driver)
    assert len(driver.find_elements(By.CLASS_NAME, "inventory_item")) == 6

def test_sort_products_name_a_to_z(driver):
    login(driver)
    wait_for_products(driver)
    Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value("az")
    names = [e.text for e in driver.find_elements(By.CLASS_NAME, "inventory_item_name")]
    assert names == sorted(names)

def test_sort_products_price_low_to_high(driver):
    login(driver)
    wait_for_products(driver)
    Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_value("lohi")
    prices = [float(e.text.replace("$", "")) for e in driver.find_elements(By.CLASS_NAME, "inventory_item_price")]
    assert prices == sorted(prices)

def test_add_product_to_cart(driver):
    login(driver)
    wait_for_products(driver)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    badge = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )
    assert badge.text == "1"

def test_remove_product_from_cart(driver):
    login(driver)
    wait_for_products(driver)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.ID, "remove-sauce-labs-backpack"))
    ).click()
    assert driver.find_elements(By.CLASS_NAME, "cart_item") == []
    assert driver.find_elements(By.CLASS_NAME, "shopping_cart_badge") == []

def test_checkout_requires_first_name(driver):
    login(driver)
    wait_for_products(driver)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "last-name").send_keys("Patil")
    driver.find_element(By.ID, "postal-code").send_keys("442001")
    driver.find_element(By.ID, "continue").click()
    error = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']"))
    )
    assert "first name" in error.text.lower()

def test_complete_checkout_successfully(driver):
    login(driver)
    wait_for_products(driver)
    driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    driver.find_element(By.ID, "checkout").click()
    driver.find_element(By.ID, "first-name").send_keys("Pawan")
    driver.find_element(By.ID, "last-name").send_keys("Patil")
    driver.find_element(By.ID, "postal-code").send_keys("442001")
    driver.find_element(By.ID, "continue").click()
    WebDriverWait(driver, 8).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "checkout_summary_container"))
    )
    driver.find_element(By.ID, "finish").click()
    confirmation = WebDriverWait(driver, 8).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
    )
    assert "thank you" in confirmation.text.lower()
