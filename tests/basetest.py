import pytest
@pytest.mark.usefixtures("setup_driver")
class BaseTest():

    @pytest.fixture(autouse=True)
    def setup(self,setup_driver):
        self.driver=setup_driver