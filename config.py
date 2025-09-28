import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # Appium Server Configuration
    APPIUM_HOST = os.getenv('APPIUM_HOST', '127.0.0.1')
    APPIUM_PORT = int(os.getenv('APPIUM_PORT', 4723))
    
    # Device Configuration
    PLATFORM_NAME = os.getenv('PLATFORM_NAME', 'Android')
    AUTOMATION_NAME = os.getenv('AUTOMATION_NAME', 'UIAutomator2')
    DEVICE_NAME = os.getenv('DEVICE_NAME', 'Android Emulator')
    PLATFORM_VERSION = os.getenv('PLATFORM_VERSION', '11.0')
    
    # App Configuration
    APP_PACKAGE = os.getenv('APP_PACKAGE')
    APP_ACTIVITY = os.getenv('APP_ACTIVITY')
    APK_PATH = os.getenv('APK_PATH')
    
    # Test Configuration
    IMPLICIT_WAIT = int(os.getenv('IMPLICIT_WAIT', 10))
    EXPLICIT_WAIT = int(os.getenv('EXPLICIT_WAIT', 20))
    
    @classmethod
    def get_desired_capabilities(cls):
        """Get desired capabilities for Appium driver"""
        capabilities = {
            'platformName': cls.PLATFORM_NAME,
            'automationName': cls.AUTOMATION_NAME,
            'deviceName': cls.DEVICE_NAME,
            'platformVersion': cls.PLATFORM_VERSION,
            'noReset': True,
            'fullReset': False,
            'newCommandTimeout': 60,
            'autoGrantPermissions': True
        }
        
        # Add app-specific capabilities if provided
        if cls.APP_PACKAGE:
            capabilities['appPackage'] = cls.APP_PACKAGE
        if cls.APP_ACTIVITY:
            capabilities['appActivity'] = cls.APP_ACTIVITY
        if cls.APK_PATH:
            capabilities['app'] = cls.APK_PATH
            
        return capabilities