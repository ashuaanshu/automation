from playwright.sync_api import sync_playwright
import time
import csv

user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

name = "John Doe"
password = "Test@1234#ky"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context(
        user_agent=user_agent,
        viewport={"width": 1366, "height": 768}
    )
   


    # Prospeo page
    page = context.new_page()
    page.goto("https://prospeo.io/")
    page.wait_for_load_state("load")

    page.click("text=Get Started")

    # Temp mail page
    temp_page = context.new_page()
    temp_page.goto("https://10minutemail.com/")
    time.sleep(5)  # Wait for email to generate

    # Wait until email generated

    email = temp_page.locator("#mail_address").input_value()
    # email = ""
    # while email == "" or email == "Loading.":
    #     email = temp_page.locator("#mail").input_value()
    #     print("Waiting email:", email)
    #     time.sleep(2)

    print("Temp Email:", email)

    # Go back to signup page
    page.bring_to_front()

    page.get_by_placeholder("First Name").fill("John")
    page.get_by_placeholder("Last Name").fill("Doe")
    page.get_by_placeholder("Email").fill(email)
    page.get_by_placeholder("Password").fill(password)
    time.sleep(3)
    page.mouse.wheel(0, 500)
    # page.wait_for_selector("button[type='submit']")
    page.locator("button[type='submit']").click()

    time.sleep(3)  # Wait for any potential redirects or popups

    # page.click(".btn:has-text('Sign Up')")

    # Go back to temp mail
    temp_page.bring_to_front()

    # Wait for verification email
    temp_page.wait_for_selector(
        "a.viewLink:has-text('Verify your Prospeo account')",
        timeout=60000
    )

    # Open email
    temp_page.locator(
        "a.viewLink:has-text('Verify your Prospeo account')"
    ).click()

    # Email iframe
    frame = temp_page.frame_locator("iframe")

    # Click verify button
    frame.locator("text=Verify Email").click()

    page.wait_for_timeout(5000)

    # Save account
    with open("prospeo_users.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([email, name, password])

    browser.close()