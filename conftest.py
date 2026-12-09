@pytest.fixture(scope='module')
def driver():
    service = Service(ChromeDriverManager().install())
    options = Options()
    
    options.add_argument("--lang=es")
    driver = webdriver.Chrome(service=service, options=options)

    driver.implicitly_wait(10)

    yield driver

    driver quit()
