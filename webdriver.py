from selenium import webdriver from selenium.webdriver.common.by import By from 
selenium.webdriver.support.ui import WebDriverWait from selenium.webdriver.support import 
expected_conditions as EC from selenium.webdriver.chrome.options import Options from 
webdriver_manager.chrome import ChromeDriverManager import time

class SeleniumCrawler:
    def __init__(self, headless=True):
        """
        Selenium 크롤러 초기화
        headless: True면 브라우저 창을 보이지 않게 실행
        """
        self.options = Options()
        
        if headless:
            self.options.add_argument('--headless')
        
        # 성능 최적화 옵션
        self.options.add_argument('--no-sandbox')
        self.options.add_argument('--disable-dev-shm-usage')
        self.options.add_argument('--disable-gpu')
        self.options.add_argument('--window-size=1920,1080')
        
        # 봇 탐지 방지
        self.options.add_argument('--disable-blink-features=AutomationControlled')
        self.options.add_experimental_option("excludeSwitches", ["enable-automation"])
        self.options.add_experimental_option('useAutomationExtension', False)
        
        self.driver = None
    
    def start_driver(self):
        """드라이버 시작"""
        try:
            self.driver = webdriver.Chrome(
                service=webdriver.chrome.service.Service(ChromeDriverManager().install()),
                options=self.options
            )
            
            # 봇 탐지 방지 스크립트
            self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
            
            print("✅ Selenium 드라이버가 시작되었습니다.")
            return True
            
        except Exception as e:
            print(f"❌ 드라이버 시작 실패: {e}")
            return False
    
    def get_page(self, url, wait_seconds=10):
        """페이지 로드 및 대기"""
        if not self.driver:
            print("❌ 드라이버가 시작되지 않았습니다.")
            return False
        
        try:
            self.driver.get(url)
            
            # 페이지 로드 완료 대기
            WebDriverWait(self.driver, wait_seconds).until(
                EC.presence_of_element_located((By.TAG_NAME, "body"))
            )
            
            print(f"✅ 페이지 로드 완료: {url}")
            return True
            
        except Exception as e:
            print(f"❌ 페이지 로드 실패: {e}")
            return False
    
    def wait_for_element(self, by, value, timeout=10):
        """특정 요소가 나타날 때까지 대기"""
        try:
            element = WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located((by, value))
            )
            return element
        except Exception as e:
            print(f"❌ 요소 대기 시간 초과: {e}")
            return None
    
    def close(self):
        """드라이버 종료"""
        if self.driver:
            self.driver.quit()
            print("✅ 드라이버가 종료되었습니다.")

# 기본 사용 예시
def selenium_basic_example():
    crawler = SeleniumCrawler(headless=False)  # 브라우저 창 보이게 설정
    
    if crawler.start_driver():
        # 테스트 페이지 방문
        if crawler.get_page("https://httpbin.org/forms/post"):
            
            # 페이지 제목 가져오기
            title = crawler.driver.title
            print(f"페이지 제목: {title}")
            
            # 폼 요소 찾기
            try:
                input_field = crawler.driver.find_element(By.NAME, "custname")
                input_field.send_keys("테스트 사용자")
                print("✅ 텍스트 입력 완료")
                
                time.sleep(2)  # 잠시 대기
                
            except Exception as e:
                print(f"❌ 요소 조작 실패: {e}")
        
        crawler.close()

# 실행
selenium_basic_example()
# 345678987654345t6y7654345678765456y7y65435676543
