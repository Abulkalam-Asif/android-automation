from appium.webdriver.webdriver import WebDriver
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import logging
from config import Config

class AppiumDriver:
    def __init__(self):
        self.driver = None
        self.wait = None
        self.setup_logging()
    
    def setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('test_automation.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    def start_session(self):
        """Start Appium session"""
        try:
            server_url = f'http://{Config.APPIUM_HOST}:{Config.APPIUM_PORT}'
            capabilities = Config.get_desired_capabilities()
            
            self.logger.info(f"Starting Appium session at {server_url}")
            self.logger.info(f"Desired capabilities: {capabilities}")
            
            # Create driver using WebDriver class with options parameter
            from appium.options.android.uiautomator2.base import UiAutomator2Options
            
            options = UiAutomator2Options()
            for key, value in capabilities.items():
                options.set_capability(key, value)
            
            self.driver = WebDriver(command_executor=server_url, options=options)
            
            if self.driver:
                self.driver.implicitly_wait(Config.IMPLICIT_WAIT)
                self.wait = WebDriverWait(self.driver, Config.EXPLICIT_WAIT)
                self.logger.info("Appium session started successfully")
                return True
            else:
                self.logger.error("Failed to create driver instance")
                return False
            
        except Exception as e:
            self.logger.error(f"Failed to start Appium session: {str(e)}")
            return False
    
    def stop_session(self):
        """Stop Appium session"""
        try:
            if self.driver:
                self.driver.quit()
                self.logger.info("Appium session stopped successfully")
        except Exception as e:
            self.logger.error(f"Error stopping session: {str(e)}")
    
    def find_element(self, locator_type, locator_value, timeout=None):
        """Find element with explicit wait"""
        if not self.driver:
            self.logger.error("Driver not initialized")
            return None
            
        try:
            wait_time = timeout or Config.EXPLICIT_WAIT
            wait = WebDriverWait(self.driver, wait_time)
            
            if locator_type == "id":
                element = wait.until(EC.presence_of_element_located((AppiumBy.ID, locator_value)))
            elif locator_type == "xpath":
                element = wait.until(EC.presence_of_element_located((AppiumBy.XPATH, locator_value)))
            elif locator_type == "accessibility_id":
                element = wait.until(EC.presence_of_element_located((AppiumBy.ACCESSIBILITY_ID, locator_value)))
            elif locator_type == "class_name":
                element = wait.until(EC.presence_of_element_located((AppiumBy.CLASS_NAME, locator_value)))
            elif locator_type == "android_uiautomator":
                element = wait.until(EC.presence_of_element_located((AppiumBy.ANDROID_UIAUTOMATOR, locator_value)))
            else:
                raise ValueError(f"Unsupported locator type: {locator_type}")
            
            self.logger.info(f"Element found: {locator_type}={locator_value}")
            return element
            
        except TimeoutException:
            self.logger.error(f"Element not found: {locator_type}={locator_value}")
            return None
        except Exception as e:
            self.logger.error(f"Error finding element: {str(e)}")
            return None
    
    def click_element(self, locator_type, locator_value, timeout=None):
        """Click element if found"""
        element = self.find_element(locator_type, locator_value, timeout)
        if element:
            try:
                element.click()
                self.logger.info(f"Clicked element: {locator_type}={locator_value}")
                return True
            except Exception as e:
                self.logger.error(f"Error clicking element: {str(e)}")
        return False
    
    def send_text(self, locator_type, locator_value, text, timeout=None):
        """Send text to element"""
        element = self.find_element(locator_type, locator_value, timeout)
        if element:
            try:
                element.clear()
                element.send_keys(text)
                self.logger.info(f"Text sent to element: {locator_type}={locator_value}")
                return True
            except Exception as e:
                self.logger.error(f"Error sending text: {str(e)}")
        return False
    
    def get_text(self, locator_type, locator_value, timeout=None):
        """Get text from element"""
        element = self.find_element(locator_type, locator_value, timeout)
        if element:
            try:
                text = element.text
                self.logger.info(f"Text retrieved: '{text}' from {locator_type}={locator_value}")
                return text
            except Exception as e:
                self.logger.error(f"Error getting text: {str(e)}")
        return None
    
    def swipe(self, start_x, start_y, end_x, end_y, duration=1000):
        """Perform swipe gesture"""
        if not self.driver:
            self.logger.error("Driver not initialized")
            return False
            
        try:
            self.driver.swipe(start_x, start_y, end_x, end_y, duration)
            self.logger.info(f"Swipe performed: ({start_x},{start_y}) -> ({end_x},{end_y})")
            return True
        except Exception as e:
            self.logger.error(f"Error performing swipe: {str(e)}")
            return False
    
    def scroll_down(self):
        """Scroll down on the screen"""
        if not self.driver:
            return False
            
        try:
            size = self.driver.get_window_size()
            start_x = size['width'] // 2
            start_y = int(size['height'] * 0.8)
            end_y = int(size['height'] * 0.2)
            return self.swipe(start_x, start_y, start_x, end_y)
        except Exception as e:
            self.logger.error(f"Error in scroll_down: {str(e)}")
            return False
    
    def scroll_up(self):
        """Scroll up on the screen"""
        if not self.driver:
            return False
            
        try:
            size = self.driver.get_window_size()
            start_x = size['width'] // 2
            start_y = int(size['height'] * 0.2)
            end_y = int(size['height'] * 0.8)
            return self.swipe(start_x, start_y, start_x, end_y)
        except Exception as e:
            self.logger.error(f"Error in scroll_up: {str(e)}")
            return False
    
    def wait_for_element(self, locator_type, locator_value, timeout=None):
        """Wait for element to be present"""
        return self.find_element(locator_type, locator_value, timeout) is not None
    
    def is_element_present(self, locator_type, locator_value):
        """Check if element is present without waiting"""
        if not self.driver:
            return False
            
        try:
            if locator_type == "id":
                self.driver.find_element(AppiumBy.ID, locator_value)
            elif locator_type == "xpath":
                self.driver.find_element(AppiumBy.XPATH, locator_value)
            elif locator_type == "accessibility_id":
                self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, locator_value)
            elif locator_type == "class_name":
                self.driver.find_element(AppiumBy.CLASS_NAME, locator_value)
            elif locator_type == "android_uiautomator":
                self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, locator_value)
            return True
        except NoSuchElementException:
            return False
        except Exception as e:
            self.logger.error(f"Error checking element presence: {str(e)}")
            return False
    
    def press_keycode(self, keycode):
        """Press Android keycode"""
        if not self.driver:
            self.logger.error("Driver not initialized")
            return False
            
        try:
            self.driver.press_keycode(keycode)
            self.logger.info(f"Pressed keycode: {keycode}")
            return True
        except Exception as e:
            self.logger.error(f"Error pressing keycode {keycode}: {str(e)}")
            return False
    
    def get_current_activity(self):
        """Get current activity"""
        if not self.driver:
            return None
            
        try:
            return self.driver.current_activity
        except Exception as e:
            self.logger.error(f"Error getting current activity: {str(e)}")
            return None
    
    def get_device_info(self):
        """Get device capabilities"""
        if not self.driver:
            return None
            
        try:
            return self.driver.capabilities
        except Exception as e:
            self.logger.error(f"Error getting device info: {str(e)}")
            return None