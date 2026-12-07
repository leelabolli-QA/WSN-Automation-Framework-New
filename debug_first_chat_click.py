"""
Debug script to understand why first chat button in Quick Chat sidebar is not clicking.
Focus: Element properties, DOM structure, and interaction barriers.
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

def debug_first_chat_click():
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        
        try:
            print("=" * 80)
            print("STEP 1: Navigate to AI conversation page")
            print("=" * 80)
            try:
                page.goto("https://dev.skilling.wadhwanifoundation.org/en/home", wait_until="networkidle", timeout=60000)
            except Exception as e:
                print(f"⚠ Navigation timeout, trying with domcontentloaded: {str(e)[:100]}")
                page.goto("https://dev.skilling.wadhwanifoundation.org/en/home", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(3000)
            
            # Click on Explore Careers to get into conversation
            explore_btn_locator = StudentAIPlanBuilderLocators.EXPLORE_CAREERS_OPTIONS_CTA
            explore_btns = page.locator(explore_btn_locator)
            if explore_btns.count() > 0:
                print("✓ Found Explore Careers button, clicking...")
                explore_btns.first.click()
                page.wait_for_load_state("networkidle")
                page.wait_for_timeout(2000)
                print("✓ Navigated to Explore Careers conversation")
            else:
                print("✗ Could not find Explore Careers button")
                browser.close()
                return
            
            page.screenshot(path="/tmp/01_explore_careers_conversation.png")
            print("✓ Screenshot 1: Explore Careers conversation page")
            
            print("\n" + "=" * 80)
            print("STEP 2: Open Quick Chat sidebar")
            print("=" * 80)
            quick_chat_arrow_locator = StudentAIPlanBuilderLocators.QUICK_CHAT_ARROW
            arrow_btns = page.locator(quick_chat_arrow_locator)
            print(f"Quick Chat arrow buttons found: {arrow_btns.count()}")
            
            if arrow_btns.count() > 0:
                arrow_btns.first.click()
                page.wait_for_timeout(1000)
                print("✓ Clicked Quick Chat arrow")
            else:
                print("✗ Quick Chat arrow not found")
                browser.close()
                return
            
            page.screenshot(path="/tmp/02_quick_chat_opened.png")
            print("✓ Screenshot 2: Quick Chat sidebar opened")
            
            print("\n" + "=" * 80)
            print("STEP 3: Analyze first chat button")
            print("=" * 80)
            first_chat_locator = StudentAIPlanBuilderLocators.FIRST_PREVIOUS_CHAT
            print(f"First Previous Chat Locator: {first_chat_locator}")
            
            first_chat_elements = page.locator(first_chat_locator)
            count = first_chat_elements.count()
            print(f"First chat button elements found: {count}")
            
            if count == 0:
                print("✗ No first chat button found!")
                print("\nDEBUGGING: Inspecting sidebar DOM...")
                
                sidebar_debug = page.evaluate("""
                    () => {
                        const list = document.querySelector('[data-testid="screen.ai-chat.history.goals.list"]');
                        
                        if (!list) {
                            const allULs = document.querySelectorAll('ul');
                            const allLists = document.querySelectorAll('[role="list"]');
                            const allListItems = document.querySelectorAll('[role="listitem"]');
                            
                            return {
                                list_found: false,
                                total_uls: allULs.length,
                                total_lists: allLists.length,
                                total_listitems: allListItems.length,
                                all_buttons: document.querySelectorAll('button').length
                            };
                        }
                        
                        return {
                            list_found: true,
                            tag: list.tagName,
                            class: list.className,
                            children_count: list.children.length,
                            visible: list.offsetParent !== null,
                            first_child: list.firstElementChild ? list.firstElementChild.tagName : null,
                            first_child_buttons: list.querySelectorAll('button').length
                        };
                    }
                """)
                
                print(f"Sidebar Debug Info: {sidebar_debug}")
                browser.close()
                return
            
            print(f"✓ Found {count} first chat element(s)")
            
            # Get the first chat button
            first_chat = first_chat_elements.first
            
            # Analyze the button properties
            print("\n" + "-" * 80)
            print("ANALYZING FIRST CHAT BUTTON PROPERTIES")
            print("-" * 80)
            
            # Basic properties
            button_props = page.evaluate("""
                (selector) => {
                    const btn = document.querySelector(selector);
                    if (!btn) return { found: false };
                    
                    const rect = btn.getBoundingClientRect();
                    const style = window.getComputedStyle(btn);
                    const parent = btn.parentElement;
                    
                    return {
                        found: true,
                        tagName: btn.tagName,
                        type: btn.type,
                        className: btn.className,
                        id: btn.id,
                        disabled: btn.disabled,
                        textContent: btn.textContent.substring(0, 100),
                        display: style.display,
                        visibility: style.visibility,
                        opacity: style.opacity,
                        pointerEvents: style.pointerEvents,
                        cursor: style.cursor,
                        width: rect.width,
                        height: rect.height,
                        top: rect.top,
                        left: rect.left,
                        inViewport: rect.top >= 0 && rect.left >= 0 && rect.bottom <= window.innerHeight && rect.right <= window.innerWidth,
                        parentTag: parent?.tagName,
                        parentClass: parent?.className,
                        zIndex: style.zIndex
                    };
                }
            """, first_chat_locator)
            
            if not button_props.get('found'):
                print("✗ Could not evaluate button properties")
            else:
                for key, value in button_props.items():
                    print(f"  {key}: {value}")
            
            # Check for overlays or event listeners
            print("\n" + "-" * 80)
            print("CHECKING FOR INTERACTION BARRIERS")
            print("-" * 80)
            
            barriers = page.evaluate("""
                (selector) => {
                    const btn = document.querySelector(selector);
                    if (!btn) return { found: false };
                    
                    const rect = btn.getBoundingClientRect();
                    const elementsAbove = document.elementsFromPoint(rect.left + rect.width/2, rect.top + rect.height/2);
                    
                    return {
                        button_at_point: elementsAbove[0]?.tagName === 'BUTTON',
                        elements_above: elementsAbove.slice(0, 5).map(el => ({
                            tag: el.tagName,
                            class: el.className.substring(0, 50),
                            id: el.id,
                            zIndex: window.getComputedStyle(el).zIndex
                        })),
                        hasPointerEventsNone: window.getComputedStyle(btn).pointerEvents === 'none',
                        hasDisplayNone: window.getComputedStyle(btn).display === 'none',
                        hasVisibilityHidden: window.getComputedStyle(btn).visibility === 'hidden',
                        opacity: window.getComputedStyle(btn).opacity
                    };
                }
            """, first_chat_locator)
            
            print(f"Button at point: {barriers.get('button_at_point')}")
            print(f"Has pointer-events:none: {barriers.get('hasPointerEventsNone')}")
            print(f"Has display:none: {barriers.get('hasDisplayNone')}")
            print(f"Has visibility:hidden: {barriers.get('hasVisibilityHidden')}")
            print(f"Opacity: {barriers.get('opacity')}")
            print(f"Elements above button (top 5):")
            for elem in barriers.get('elements_above', []):
                print(f"  {elem}")
            
            # Try click
            print("\n" + "=" * 80)
            print("STEP 4: Attempt to click first chat button")
            print("=" * 80)
            
            try:
                # Scroll into view
                print("1. Scrolling into view...")
                first_chat.scroll_into_view_if_needed()
                page.wait_for_timeout(500)
                
                # Get fresh element reference after scroll
                first_chat_elements = page.locator(first_chat_locator)
                first_chat = first_chat_elements.first
                
                # Check if still visible
                is_visible = first_chat.is_visible()
                is_enabled = first_chat.is_enabled()
                print(f"2. Visible after scroll: {is_visible}")
                print(f"3. Enabled: {is_enabled}")
                
                # Try different click methods
                print("4. Attempting click method 1 (direct click)...")
                first_chat.click(timeout=5000)
                page.wait_for_timeout(2000)
                
                # Check if anything changed (page navigation, element change, etc.)
                print("✓ Click succeeded!")
                page.screenshot(path="/tmp/03_after_click.png")
                print("✓ Screenshot 3: After click")
                
            except Exception as e:
                print(f"✗ Click method 1 failed: {str(e)[:200]}")
                
                # Try method 2: Double click
                try:
                    print("\n5. Attempting click method 2 (double click)...")
                    first_chat.dblclick(timeout=5000)
                    page.wait_for_timeout(2000)
                    print("✓ Double click succeeded!")
                    page.screenshot(path="/tmp/03_after_dblclick.png")
                except Exception as e2:
                    print(f"✗ Click method 2 failed: {str(e2)[:200]}")
                    page.screenshot(path="/tmp/03_click_failed.png")
                    
                    # Try method 3: Force click via JavaScript
                    try:
                        print("\n6. Attempting click method 3 (JavaScript click)...")
                        page.evaluate(f"document.querySelector('{first_chat_locator}')?.click()")
                        page.wait_for_timeout(2000)
                        print("✓ JavaScript click succeeded!")
                        page.screenshot(path="/tmp/03_after_js_click.png")
                    except Exception as e3:
                        print(f"✗ Click method 3 failed: {str(e3)[:200]}")
                        
                        # Try method 4: Dispatch click event
                        try:
                            print("\n7. Attempting click method 4 (dispatch mouse event)...")
                            page.evaluate(f"""
                                () => {{
                                    const btn = document.querySelector('{first_chat_locator}');
                                    btn.dispatchEvent(new MouseEvent('click', {{ bubbles: true }}));
                                }}
                            """)
                            page.wait_for_timeout(2000)
                            print("✓ Dispatch event succeeded!")
                            page.screenshot(path="/tmp/03_after_event.png")
                        except Exception as e4:
                            print(f"✗ Click method 4 failed: {str(e4)[:200]}")
                            print("\n✗ ALL CLICK METHODS FAILED!")
                            print("\nPossible causes:")
                            print("  1. Element is disabled or readonly")
                            print("  2. Element is covered by overlay")
                            print("  3. Element is in an iframe")
                            print("  4. Event listeners are preventing click")
                            print("  5. Element is dynamically generated and becomes stale")
            
            print("\n✓ Debug session completed!")
            
        finally:
            browser.close()

if __name__ == "__main__":
    debug_first_chat_click()
