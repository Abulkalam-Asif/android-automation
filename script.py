#!/usr/bin/env python3
"""
Appium automation script for Punjab Anti Dengue application
"""

import time
import sys
from appium_driver import AppiumDriver

def find_and_launch_app(appium_driver, app_name):
    """Find and launch an app by name"""
    print(f"Looking for '{app_name}' app...")
    
    try:
        # First, go to home screen
        appium_driver.press_keycode(3)  # Home key
        time.sleep(2)
        
        # Try to find the app on home screen first
        app_found = False
        
        # Look for the app icon using text
        selectors_to_try = [
            f'new UiSelector().text("{app_name}")',
            f'new UiSelector().textContains("Punjab")',
            f'new UiSelector().textContains("Dengue")',
            f'new UiSelector().textContains("Anti")',
            f'new UiSelector().description("{app_name}")',
            f'new UiSelector().descriptionContains("Punjab")'
        ]
        
        for selector in selectors_to_try:
            try:
                element = appium_driver.find_element("android_uiautomator", selector)
                if element:
                    print(f"✓ Found app using selector: {selector}")
                    element.click()
                    print(f"✓ Launched {app_name}")
                    time.sleep(3)  # Wait for app to load
                    return True
            except Exception:
                continue
        
        # If not found on home screen, try opening app drawer
        print("App not found on home screen, checking app drawer...")
        
        # Swipe up to open app drawer (this varies by launcher)
        size = appium_driver.driver.get_window_size()
        start_x = size['width'] // 2
        start_y = int(size['height'] * 0.8)
        end_y = int(size['height'] * 0.2)
        
        appium_driver.swipe(start_x, start_y, start_x, end_y)
        time.sleep(2)
        
        # Try to find the app in app drawer
        for selector in selectors_to_try:
            try:
                element = appium_driver.find_element("android_uiautomator", selector)
                if element:
                    print(f"✓ Found app in app drawer using selector: {selector}")
                    element.click()
                    print(f"✓ Launched {app_name}")
                    time.sleep(3)
                    return True
            except Exception:
                continue
        
        # If still not found, try using package name if known
        print("Trying alternative method - using activity manager...")
        try:
            # List of possible package names for Punjab Anti Dengue app
            possible_packages = [
                "com.punjab.antidengue",
                "com.govt.punjab.dengue", 
                "pk.gov.punjab.dengue",
                "com.punjab.dengue"
            ]
            
            # Get list of installed packages
            print("Checking installed packages...")
            # Note: This would require ADB access, for now we'll skip this step
            
        except Exception as e:
            print(f"Package search error: {e}")
        
        print(f"✗ Could not find '{app_name}' app")
        return False
        
    except Exception as e:
        print(f"Error while searching for app: {e}")
        return False

def click_plus_button(appium_driver):
    """Click on the + button using the Urdu text 'جنرل' (General)"""
    print("Looking for the button with Urdu text 'جنرل' (General)...")
    
    try:
        # Wait a moment for the screen to stabilize
        time.sleep(2)
        
        # Use the selector that works - exact Urdu text match
        selector = 'new UiSelector().text("جنرل")'
        print(f"Using selector: {selector}")
        
        element = appium_driver.find_element("android_uiautomator", selector, timeout=10)
        if element:
            print("✓ Found element with 'جنرل' text")
            element.click()
            print("✓ Successfully clicked on the 'جنرل' (General) button")
            return True
        else:
            print("✗ Could not find element with 'جنرل' (General) text")
            return False
        
    except Exception as e:
        print(f"Error while looking for 'جنرل' button: {e}")
        return False

def click_garbage_button(appium_driver):
    """Click on the 'کوڑا کرکٹ' (Garbage) button"""
    print("Looking for the button with Urdu text 'کوڑا کرکٹ' (Garbage)...")
    
    try:
        # Wait a moment for the screen to stabilize
        time.sleep(2)
        
        # Use the selector for Urdu text "کوڑا کرکٹ"
        selector = 'new UiSelector().text("کوڑا کرکٹ")'
        print(f"Using selector: {selector}")
        
        element = appium_driver.find_element("android_uiautomator", selector, timeout=10)
        if element:
            print("✓ Found element with 'کوڑا کرکٹ' text")
            element.click()
            print("✓ Successfully clicked on the 'کوڑا کرکٹ' (Garbage) button")
            return True
        else:
            print("✗ Could not find element with 'کوڑا کرکٹ' (Garbage) text")
            return False
        
    except Exception as e:
        print(f"Error while looking for 'کوڑا کرکٹ' button: {e}")
        return False

def click_before_camera_button(appium_driver):
    """Click on the 'Before' camera button"""
    print("Looking for the 'Before' camera button...")
    
    try:
        # Wait a moment for the screen to stabilize
        time.sleep(2)
        
        # Try to find the Before button using text
        selector = 'new UiSelector().text("Before")'
        print(f"Using selector: {selector}")
        
        element = appium_driver.find_element("android_uiautomator", selector, timeout=10)
        if element:
            print("✓ Found 'Before' button")
            element.click()
            print("✓ Successfully clicked on the 'Before' camera button")
            return True
        else:
            print("✗ Could not find 'Before' button")
            return False
        
    except Exception as e:
        print(f"Error while looking for 'Before' button: {e}")
        return False

def capture_and_confirm_image(appium_driver):
    """Capture image using camera and confirm it"""
    print("Capturing image...")
    
    try:
        # Wait for camera interface to load
        time.sleep(3)
        
        # Use the working camera selector
        camera_selector = 'new UiSelector().description("Shutter")'
        print(f"Using camera selector: {camera_selector}")
        
        element = appium_driver.find_element("android_uiautomator", camera_selector, timeout=10)
        if element:
            print("✓ Found camera button")
            element.click()
            print("✓ Clicked camera capture button")
        else:
            print("✗ Could not find camera capture button")
            return False
        
        # Wait for image to be captured
        time.sleep(2)
        
        # Use the working confirmation selector
        confirm_selector = 'new UiSelector().description("Done")'
        print(f"Using confirmation selector: {confirm_selector}")
        
        element = appium_driver.find_element("android_uiautomator", confirm_selector, timeout=10)
        if element:
            print("✓ Found confirmation button")
            element.click()
            print("✓ Clicked confirmation button")
        else:
            print("✗ Could not find confirmation button")
            return False
        
        print("✓ Successfully captured and confirmed image")
        return True
        
    except Exception as e:
        print(f"Error during image capture and confirmation: {e}")
        return False

def click_after_camera_button(appium_driver):
    """Click on the 'After' camera button"""
    print("Looking for the 'After' camera button...")
    
    try:
        # Wait for screen to stabilize
        time.sleep(2)
        
        # Use the working selector for After button
        selector = 'new UiSelector().text("After")'
        print(f"Using selector: {selector}")
        
        element = appium_driver.find_element("android_uiautomator", selector, timeout=10)
        if element:
            print("✓ Found 'After' button")
            element.click()
            print("✓ Successfully clicked on the 'After' camera button")
            return True
        else:
            print("✗ Could not find 'After' button")
            return False
        
    except Exception as e:
        print(f"Error while looking for 'After' button: {e}")
        return False

def select_town_dropdown(appium_driver, town_name="Haroonabad"):
    """Select town from dropdown"""
    print(f"Selecting town: {town_name}")
    
    try:
        # Wait for form to stabilize
        time.sleep(2)
        
        # Click on town dropdown - look for "Select town" or the dropdown itself
        town_selectors = [
            'new UiSelector().text("Select town")',
            'new UiSelector().textContains("Select town")',
            'new UiSelector().text("Haroonabad")',  # If it already shows Haroonabad
            'new UiSelector().className("android.widget.Spinner")',
        ]
        
        dropdown_clicked = False
        for selector in town_selectors:
            try:
                element = appium_driver.find_element("android_uiautomator", selector, timeout=3)
                if element:
                    print(f"✓ Found town dropdown using: {selector}")
                    element.click()
                    print("✓ Clicked town dropdown")
                    dropdown_clicked = True
                    break
            except Exception:
                continue
        
        if not dropdown_clicked:
            print("✗ Could not find town dropdown")
            return False
        
        # Wait for dropdown options to appear
        time.sleep(2)
        
        # Select Haroonabad from the dropdown options
        haroonabad_element = appium_driver.find_element("android_uiautomator", 
                                                       f'new UiSelector().text("{town_name}")', 
                                                       timeout=10)
        if haroonabad_element:
            print(f"✓ Found {town_name} option")
            haroonabad_element.click()
            print(f"✓ Selected {town_name}")
            return True
        else:
            print(f"✗ Could not find {town_name} option")
            return False
        
    except Exception as e:
        print(f"Error selecting town: {e}")
        return False

def select_uc_dropdown(appium_driver, uc_value="15/1R"):
    """Select UC from dropdown"""
    print(f"Selecting UC: {uc_value}")
    
    try:
        # Wait for previous action to complete
        time.sleep(2)
        
        # Click on UC dropdown
        uc_selectors = [
            'new UiSelector().text("Please select UC")',
            'new UiSelector().textContains("Please select UC")',
            'new UiSelector().textContains("select UC")',
        ]
        
        dropdown_clicked = False
        for selector in uc_selectors:
            try:
                element = appium_driver.find_element("android_uiautomator", selector, timeout=3)
                if element:
                    print(f"✓ Found UC dropdown using: {selector}")
                    element.click()
                    print("✓ Clicked UC dropdown")
                    dropdown_clicked = True
                    break
            except Exception:
                continue
        
        if not dropdown_clicked:
            print("✗ Could not find UC dropdown")
            return False
        
        # Wait for dropdown options to appear
        time.sleep(2)
        
        # Select 15/1R from the dropdown options
        uc_element = appium_driver.find_element("android_uiautomator", 
                                               f'new UiSelector().text("{uc_value}")', 
                                               timeout=10)
        if uc_element:
            print(f"✓ Found {uc_value} option")
            uc_element.click()
            print(f"✓ Selected {uc_value}")
            return True
        else:
            print(f"✗ Could not find {uc_value} option")
            return False
        
    except Exception as e:
        print(f"Error selecting UC: {e}")
        return False

def select_indoor_radio(appium_driver):
    """Select Indoor radio button"""
    print("Selecting Indoor radio button...")
    
    try:
        # Wait for form to be ready
        time.sleep(2)
        
        # Look for Indoor radio button
        indoor_selectors = [
            'new UiSelector().text("Indoor")',
            'new UiSelector().textContains("Indoor")',
            'new UiSelector().className("android.widget.RadioButton").text("Indoor")',
        ]
        
        for selector in indoor_selectors:
            try:
                element = appium_driver.find_element("android_uiautomator", selector, timeout=3)
                if element:
                    print(f"✓ Found Indoor radio button using: {selector}")
                    element.click()
                    print("✓ Selected Indoor radio button")
                    return True
            except Exception:
                continue
        
        print("✗ Could not find Indoor radio button")
        return False
        
    except Exception as e:
        print(f"Error selecting Indoor radio button: {e}")
        return False

def click_save_button(appium_driver):
    """Click on Save button"""
    print("Looking for Save button...")
    
    try:
        # Wait for form to be complete
        time.sleep(2)
        
        # Look for Save button
        save_selectors = [
            'new UiSelector().text("SAVE")',
            'new UiSelector().textContains("SAVE")',
            'new UiSelector().text("Save")',
            'new UiSelector().textContains("Save")',
        ]
        
        for selector in save_selectors:
            try:
                element = appium_driver.find_element("android_uiautomator", selector, timeout=3)
                if element:
                    print(f"✓ Found Save button using: {selector}")
                    element.click()
                    print("✓ Clicked Save button")
                    return True
            except Exception:
                continue
        
        print("✗ Could not find Save button")
        return False
        
    except Exception as e:
        print(f"Error clicking Save button: {e}")
        return False

def navigate_to_main_screen(appium_driver):
    """Navigate to the main dashboard screen"""
    print("Checking if we need to navigate to main screen...")
    
    try:
        # Check current activity
        current_activity = appium_driver.get_current_activity()
        print(f"Current activity: {current_activity}")
        
        # If we're in SubmitActivity, we need to go back
        if "SubmitActivity" in str(current_activity):
            print("Currently in Submit activity, navigating back...")
            
            # Try pressing back button
            appium_driver.press_keycode(4)  # Back key
            time.sleep(2)
            
            # Check if we're now on the main screen by looking for Dashboard text
            try:
                dashboard_element = appium_driver.find_element("android_uiautomator", 
                                                             'new UiSelector().text("Dashboard")', 
                                                             timeout=5)
                if dashboard_element:
                    print("✓ Successfully navigated to Dashboard")
                    return True
            except Exception:
                pass
                
            # If Dashboard not found, try pressing back again or home
            print("Trying to navigate to home...")
            appium_driver.press_keycode(3)  # Home key
            time.sleep(2)
            
            # Launch app again
            try:
                app_element = appium_driver.find_element("android_uiautomator", 
                                                       'new UiSelector().text("Punjab Anti Dengue")', 
                                                       timeout=5)
                if app_element:
                    app_element.click()
                    time.sleep(3)
                    print("✓ Re-launched app")
            except Exception as e:
                print(f"Could not re-launch app: {e}")
        
        print("✓ Navigation completed")
        return True
        
    except Exception as e:
        print(f"Error during navigation: {e}")
        return True  # Continue anyway

def main():
    """Main function for Punjab Anti Dengue app automation"""
    print("Starting Punjab Anti Dengue App Automation...")
    
    # Initialize Appium driver
    appium_driver = AppiumDriver()
    
    try:
        # Start Appium session
        print("Connecting to device...")
        if not appium_driver.start_session():
            print("Failed to start Appium session. Make sure:")
            print("1. Appium server is running")
            print("2. Android device/emulator is connected")
            print("3. Configuration in .env file is correct")
            return False
        
        print("✓ Connected to device successfully!")
        
        # Get device information
        print("\n--- Device Information ---")
        try:
            current_activity = appium_driver.get_current_activity()
            print(f"Current Activity: {current_activity}")
            
            device_info = appium_driver.get_device_info()
            if device_info:
                print(f"Platform: {device_info.get('platformName', 'Unknown')}")
                print(f"Platform Version: {device_info.get('platformVersion', 'Unknown')}")
                print(f"Device Name: {device_info.get('deviceName', 'Unknown')}")
        except Exception as e:
            print(f"Error getting device info: {e}")
        
        # Step 1: Launch Punjab Anti Dengue Application
        print("\n--- Step 1: Launching Punjab Anti Dengue Application ---")
        app_launched = find_and_launch_app(appium_driver, "Punjab Anti Dengue")
        
        if not app_launched:
            print("✗ Failed to launch Punjab Anti Dengue app")
            print("Please make sure the app is installed on the device")
            return False
        
        # Wait for app to fully load
        time.sleep(5)
        
        # Check current activity after launching app
        try:
            current_activity = appium_driver.get_current_activity()
            print(f"Current Activity after app launch: {current_activity}")
        except Exception as e:
            print(f"Could not get current activity: {e}")
        
        print("\n--- Punjab Anti Dengue App Launched Successfully! ---")
        
        # Step 2: Navigate to main screen first
        print("\n--- Step 2: Navigating to main screen ---")
        navigate_to_main_screen(appium_driver)
        
        # Step 3: Click on the + button at the bottom
        print("\n--- Step 3: Clicking on the + button ---")
        plus_button_clicked = click_plus_button(appium_driver)
        
        if not plus_button_clicked:
            print("✗ Failed to click the + button")
            return False
        
        print("✓ Successfully clicked the + button!")
        
        # Wait for the next screen to load
        time.sleep(3)
        
        # Step 4: Click on "کوڑا کرکٹ" (Garbage) button
        print("\n--- Step 4: Clicking on 'کوڑا کرکٹ' (Garbage) button ---")
        garbage_button_clicked = click_garbage_button(appium_driver)
        
        if not garbage_button_clicked:
            print("✗ Failed to click the 'کوڑا کرکٹ' button")
            return False
        
        print("✓ Successfully clicked 'کوڑا کرکٹ' button!")
        
        # Wait for the garbage form to load
        time.sleep(3)
        
        # Step 5: Click on "Before" camera button
        print("\n--- Step 5: Clicking on 'Before' camera button ---")
        before_button_clicked = click_before_camera_button(appium_driver)
        
        if not before_button_clicked:
            print("✗ Failed to click the 'Before' camera button")
            return False
        
        print("✓ Successfully clicked 'Before' camera button!")
        
        # Wait for camera interface to load
        time.sleep(3)
        
        # Step 6: Capture image and confirm
        print("\n--- Step 6: Capturing and confirming image ---")
        image_captured = capture_and_confirm_image(appium_driver)
        
        if not image_captured:
            print("✗ Failed to capture and confirm image")
            return False
        
        print("✓ Successfully captured and confirmed image!")
        
        # Wait for the app to process and return to previous screen
        time.sleep(3)
        
        # Step 7: Click on "After" camera button
        print("\n--- Step 7: Clicking on 'After' camera button ---")
        after_button_clicked = click_after_camera_button(appium_driver)
        
        if not after_button_clicked:
            print("✗ Failed to click 'After' camera button")
            return False
        
        print("✓ Successfully clicked 'After' camera button!")
        
        # Wait for camera interface to load
        time.sleep(3)
        
        # Step 8: Capture After image and confirm
        print("\n--- Step 8: Capturing and confirming After image ---")
        after_image_captured = capture_and_confirm_image(appium_driver)
        
        if not after_image_captured:
            print("✗ Failed to capture and confirm After image")
            return False
        
        print("✓ Successfully captured and confirmed After image!")
        
        # Wait for form to reload
        time.sleep(3)
        
        # Step 9: Select Town dropdown (Haroonabad)
        print("\n--- Step 9: Selecting Town (Haroonabad) ---")
        town_selected = select_town_dropdown(appium_driver, "Haroonabad")
        
        if not town_selected:
            print("✗ Failed to select town")
            return False
        
        print("✓ Successfully selected Haroonabad!")
        
        # Step 10: Select UC dropdown (15/1R)
        print("\n--- Step 10: Selecting UC (15/1R) ---")
        uc_selected = select_uc_dropdown(appium_driver, "15/1R")
        
        if not uc_selected:
            print("✗ Failed to select UC")
            return False
        
        print("✓ Successfully selected 15/1R!")
        
        # Step 11: Select Indoor radio button
        print("\n--- Step 11: Selecting Indoor radio button ---")
        indoor_selected = select_indoor_radio(appium_driver)
        
        if not indoor_selected:
            print("✗ Failed to select Indoor radio button")
            return False
        
        print("✓ Successfully selected Indoor!")
        
        # Step 12: Click Save button
        print("\n--- Step 12: Clicking Save button ---")
        save_clicked = click_save_button(appium_driver)
        
        if not save_clicked:
            print("✗ Failed to click Save button")
            return False
        
        print("✓ Successfully clicked Save button!")
        
        # Wait for save to complete
        time.sleep(5)
        
        # Keep the session alive for manual testing if needed
        print("\nAll steps completed successfully! Form has been saved. Press Enter to continue or Ctrl+C to exit...")
        input()
        
        return True
        
    except Exception as e:
        print(f"Demo failed with error: {e}")
        return False
        
    finally:
        # Always clean up
        print("\nCleaning up...")
        appium_driver.stop_session()

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)