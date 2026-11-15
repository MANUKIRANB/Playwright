class Dashboard:

    def __init__(self, page):
        self.page = page

    def addproductstocart(self):
        iphoneproduct = self.page.locator("app-card").filter(has_text="iphone X")
        iphoneproduct.get_by_role("button").click()
        samsungproduct = self.page.locator("app-card").filter(has_text="Samsung Note 8")
        samsungproduct.get_by_role("button").click()
        self.page.get_by_text("Checkout").click()
