"""
Debug script to inspect Quick Chat sidebar and first chat button
This script will navigate to the AI Plan Builder conversation page to check for Quick Chat
"""
import importlib.util
from pathlib import Path
from playwright.sync_api import sync_playwright

# Load locators dynamically
_LOCATOR_MODULE_PATH = Path.cwd() / "locators" / "new_user_locators" / "student_AI_PlanBuilder.locators.py"
_LOCATOR_SPEC = importlib.util.spec_from_file_location("_student_ai_plan_builder_locators", _LOCATOR_MODULE_PATH)
_LOCATOR_MODULE = importlib.util.module_from_spec(_LOCATOR_SPEC)
_LOCATOR_SPEC.loader.exec_module(_LOCATOR_MODULE)
StudentAIPlanBuilderLocators = _LOCATOR_MODULE.StudentAIPlanBuilderLocators

def debug_quick_chat():
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        print("Step 1: Navigating to home page...")
        page.goto("https://dev.skilling.wadhwanifoundation.org/en/home", wait_until="networkidle")
        page.wait_for_timeout(2000)
        page.screenshot(path="01_home_page.png")
        print("✓ Screenshot 1: Home page")
        
        # Check for Quick Chat arrow on home page
        quick_chat_arrow = StudentAIPlanBuilderLocators.QUICK_CHAT_ARROW
        print(f"\nSearching for Quick Chat Arrow: {quick_chat_arrow}")
        
        arrow_elements = page.locator(quick_chat_arrow)
        print(f"Quick Chat Arrow Elements on Home: {arrow_elements.count()}")
        
        if arrow_elements.count() == 0:
            print("✗ Quick Chat arrow NOT on home page")
            print("\nLet's check if it's in the AI conversation page...")
            
            # Try to find any chat or conversation related elements
            print("\nSearching for chat-related elements on home page:")
            
            # Look for elements with 'chat' in test id or class
            chat_elements = page.locator("[data-testid*='chat' i], [class*='chat' i]")
            print(f"  Elements with 'chat': {chat_elements.count()}")
            
            # Look for Quick Chat text anywhere
            quick_chat_text = page.locator("text=Quick Chat")
            print(f"  'Quick Chat' text elements: {quick_chat_text.count()}")
            
            # Look for History button/link
            history_elements = page.locator("[aria-label*='history' i], [aria-label*='chat' i]")
            print(f"  Elements with 'history' or 'chat' in aria-label: {history_elements.count()}")
            
            # List all buttons
            all_buttons = page.locator("button")
            print(f"\n  Total buttons on page: {all_buttons.count()}")
            
            # Print first 10 button labels
            print("  First 10 buttons:")
            for i in range(min(10, all_buttons.count())):
                btn = all_buttons.nth(i)
                try:
                    text = btn.inner_text()[:50]
                    aria_label = btn.get_attribute("aria-label") or ""
                    title = btn.get_attribute("title") or ""
                    print(f"    {i}: text='{text}' | aria-label='{aria_label}' | title='{title}'")
                except:
                    pass
            
            # Check if there's a conversation/chat link we need to click first
            print("\n\nLooking for ways to access Quick Chat...")
            
            # Try clicking on "Explore careers options" to enter conversation
            explore_btn = page.locator(StudentAIPlanBuilderLocators.EXPLORE_CAREERS_OPTIONS_CTA)
            print(f"Found 'Explore careers options' button: {explore_btn.count() > 0}")
            
            if explore_btn.count() > 0:
                print("Clicking 'Explore careers options'...")
                explore_btn.click()
                page.wait_for_timeout(3000)
                page.screenshot(path="02_explore_careers_conversation.png")
                print("✓ Screenshot 2: In Explore careers conversation")
                
                # Now check for Quick Chat arrow in conversation
                arrow_elements_in_conv = page.locator(quick_chat_arrow)
                print(f"\nQuick Chat Arrow in Conversation: {arrow_elements_in_conv.count()}")
                
                if arrow_elements_in_conv.count() > 0:
                    print("✓ Quick Chat arrow FOUND in conversation!")
                    
                    # Examine the Quick Chat components
                    print("\nQuick Chat Components in Conversation:")
                    
                    # Check for the button
                    btn = arrow_elements_in_conv.first
                    print(f"  Button visible: {btn.is_visible()}")
                    print(f"  Button enabled: {btn.is_enabled()}")
                    
                    # Click it
                    btn.click()
                    page.wait_for_timeout(2000)
                    page.screenshot(path="03_quick_chat_opened.png")
                    print("✓ Screenshot 3: Quick Chat sidebar opened")
                    
                    # Now check for first chat
                    first_chat_locator = StudentAIPlanBuilderLocators.FIRST_PREVIOUS_CHAT
                    print(f"\nFirst Chat Locator: {first_chat_locator}")
                    
                    first_chat_elements = page.locator(first_chat_locator)
                    print(f"First Chat Elements Found: {first_chat_elements.count()}")
                    
                    if first_chat_elements.count() > 0:
                        first_chat = first_chat_elements.first
                        print(f"✓ First chat found!")
                        print(f"  Text: '{first_chat.inner_text()}'")
                        print(f"  Visible: {first_chat.is_visible()}")
                        print(f"  Enabled: {first_chat.is_enabled()}")
                        
                        # Try to click it
                        print("\nAttempting to click first chat...")
                        first_chat.scroll_into_view_if_needed()
                        page.wait_for_timeout(500)
                        first_chat.click(timeout=5000)
                        page.wait_for_timeout(2000)
                        page.screenshot(path="04_first_chat_selected.png")
                        print("✓ Screenshot 4: First chat selected")
                        print("✓ SUCCESS: First chat was clicked!")
                    else:
                        print("✗ No first chat elements found")
                        # Inspect the DOM
                        print("\nInspecting sidebar DOM...")
                        sidebar_info = page.evaluate("""
                            () => {
                                const list = document.querySelector('[data-testid="screen.ai-chat.history.goals.list"]');
                                if (!list) {
                                    return { found: false, available_lists: document.querySelectorAll('ul, [role="list"]').length };
                                }
                                return {
                                    found: true,
                                    tag: list.tagName,
                                    children: list.children.length,
                                    visible: list.offsetParent !== null,
                                    buttons_in_list: list.querySelectorAll('button').length
                                };
                            }
                        """)
                        print(f"  Sidebar Info: {sidebar_info}")
                else:
                    print("✗ Quick Chat arrow NOT found even in conversation!")
        else:
            print("✓ Quick Chat arrow found on home page!")
        
        browser.close()
        print("\n✓ Debug session completed!")

if __name__ == "__main__":
    debug_quick_chat()

