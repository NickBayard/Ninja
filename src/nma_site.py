from playwright.sync_api import sync_playwright

from config import SiteConfig


class Site:
    def __init__(self, site_config: SiteConfig):
        self.config = site_config
        self.page = None

    def run(self):
        with sync_playwright() as playwright_context:
            browser = playwright_context.chromium.launch()
            self.page = browser.new_page()
            self.page.goto("https://ninjamasterapp.com/")
            self.page.set_default_timeout(5000)

            self.login()

    def login(self):
        breakpoint()
        self.page.get_by_role('link', name='Login').click()
        self.page.locator('#user_email').fill(self.config.email)
        self.page.locator('#user_password').fill(self.config.password)
        self.page.get_by_role('button', name='Log in').click()