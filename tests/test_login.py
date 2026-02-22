from config.settings import DEFAULT_USERNAME, DEFAULT_PASSWORD

def test_login_success(login_page):
    login_page.login(DEFAULT_USERNAME,DEFAULT_PASSWORD)
    assert login_page.is_logged_in()