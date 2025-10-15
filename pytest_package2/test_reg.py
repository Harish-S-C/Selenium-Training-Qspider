class TestRegister:
    def test_reglink(self,launchbrowser):
        launchbrowser.find_element("xpath","//a[text()='Register']").click()

    def test_radiobtn(self,launchbrowser):
        launchbrowser.find_element("id","gender-male").click()

    def test_Firstname(self,launchbrowser):
        launchbrowser.find_element("id","FirstName").send_keys("Harish")

    def test_Lastname(self,launchbrowser):
        launchbrowser.find_element("id","LastName").send_keys("Chikkammanavar")

    def test_Regemail(self,launchbrowser):
        launchbrowser.find_element("id","Email").send_keys("harishsc10@gmail.com")

    def test_RegPwd(self,launchbrowser):
        launchbrowser.find_element("id","Password").send_keys("Harish@123")

    def test_Cpwd(self,launchbrowser):
        launchbrowser.find_element("id","ConfirmPassword").send_keys("Harish@123")

