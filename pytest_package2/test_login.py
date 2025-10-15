class TestLogin:

    def test_Loginlink(self,launchbrowser):
        launchbrowser.find_element("xpath","//a[text()='Log in']").click()

    def test_LogEmail(self,launchbrowser):
        launchbrowser.find_element("id","Email").send_keys("harishsc10@gmail.com")

    def test_LogPwd(self,launchbrowser):
        launchbrowser.find_element("id","Password").send_keys("Harish@123")
