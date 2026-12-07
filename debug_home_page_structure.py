"""
Debug script to thoroughly analyze home page structure and find Quick Chat elements.
"""
import asyncio
import json
from playwright.async_api import async_playwright


async def debug_home_page():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context()
        page = await context.new_page()
        
        try:
            print("=" * 80)
            print("STEP 1: Navigate to home page")
            print("=" * 80)
            await page.goto("https://www.wadhwaniskilling.ai/", wait_until="networkidle", timeout=60000)
            await page.wait_for_timeout(2000)
            
            # Take screenshot
            await page.screenshot(path="/tmp/01_home_page.png")
            print("✓ Screenshot 1: Home page")
            
            # Get all buttons on the page
            print("\n" + "=" * 80)
            print("STEP 2: Analyze all buttons on home page")
            print("=" * 80)
            buttons = await page.query_selector_all("button")
            print(f"Total buttons found: {len(buttons)}")
            for i, btn in enumerate(buttons):
                text = await btn.inner_text()
                aria_label = await btn.get_attribute("aria-label")
                title = await btn.get_attribute("title")
                data_testid = await btn.get_attribute("data-testid")
                print(f"  Button {i}: text='{text}' | aria-label='{aria_label}' | title='{title}' | data-testid='{data_testid}'")
            
            # Look for elements with 'history' in aria-label
            print("\n" + "=" * 80)
            print("STEP 3: Search for 'history' related elements")
            print("=" * 80)
            history_elements = await page.query_selector_all("[aria-label*='history' i]")
            print(f"Elements with 'history' in aria-label: {len(history_elements)}")
            for i, elem in enumerate(history_elements):
                tag = elem.name if hasattr(elem, 'name') else await page.evaluate(f'e => e.tagName', elem)
                aria_label = await elem.get_attribute("aria-label")
                text = await elem.inner_text()
                print(f"  Element {i}: tag={tag} | aria-label='{aria_label}' | text='{text}'")
            
            # Look for elements with 'chat' in any attribute
            print("\n" + "=" * 80)
            print("STEP 4: Search for 'chat' related elements")
            print("=" * 80)
            chat_buttons = await page.query_selector_all("button:has-text('Chat'), [role='button']:has-text('Chat')")
            print(f"Elements with 'Chat' text: {len(chat_buttons)}")
            
            # Look for elements with specific aria-labels
            print("\n" + "=" * 80)
            print("STEP 5: Search for Open history button")
            print("=" * 80)
            open_history = await page.query_selector_all("button[aria-label='Open history']")
            print(f"Buttons with aria-label='Open history': {len(open_history)}")
            
            # Look at all SVG icons that might be history/chat
            print("\n" + "=" * 80)
            print("STEP 6: Analyze all clickable elements")
            print("=" * 80)
            clickables = await page.query_selector_all("[role='button'], button, a[href], [onclick]")
            print(f"Total clickable elements: {len(clickables)}")
            print("\nFirst 20 clickable elements:")
            for i, elem in enumerate(clickables[:20]):
                try:
                    text = await elem.inner_text()
                    aria_label = await elem.get_attribute("aria-label")
                    role = await elem.get_attribute("role")
                    if text or aria_label:
                        print(f"  {i}: text='{text}' | aria-label='{aria_label}' | role='{role}'")
                except:
                    pass
            
            # Look for the AI Plan Builder card and any elements within it
            print("\n" + "=" * 80)
            print("STEP 7: Analyze AI Plan Builder card structure")
            print("=" * 80)
            ai_card = await page.query_selector("div[data-testid='home.goal-plan.card.entry']")
            if ai_card:
                print("✓ Found AI Plan Builder card")
                # Get all buttons in this card
                card_buttons = await ai_card.query_selector_all("button")
                print(f"  Buttons in AI card: {len(card_buttons)}")
                for i, btn in enumerate(card_buttons):
                    text = await btn.inner_text()
                    aria_label = await btn.get_attribute("aria-label")
                    print(f"    Button {i}: text='{text}' | aria-label='{aria_label}'")
            else:
                print("✗ AI Plan Builder card NOT found")
            
            # Look at the page's full HTML structure for any hidden quick chat elements
            print("\n" + "=" * 80)
            print("STEP 8: Search entire DOM for Quick Chat references")
            print("=" * 80)
            quick_chat_text = await page.query_selector_all("//*[contains(text(), 'Quick Chat')]")
            print(f"Elements containing 'Quick Chat' text: {len(quick_chat_text)}")
            for i, elem in enumerate(quick_chat_text):
                try:
                    text = await elem.inner_text()
                    visible = await elem.is_visible()
                    print(f"  Element {i}: visible={visible} | text='{text}'")
                except:
                    pass
            
            # Check the HTML body content
            print("\n" + "=" * 80)
            print("STEP 9: Check if 'Quick Chat' exists anywhere in the page")
            print("=" * 80)
            body_html = await page.content()
            if "Quick Chat" in body_html:
                print("✓ 'Quick Chat' found in page HTML")
                # Count occurrences
                count = body_html.count("Quick Chat")
                print(f"  Occurrences: {count}")
            else:
                print("✗ 'Quick Chat' NOT found in page HTML - feature may not be available")
            
            if "Open history" in body_html:
                print("✓ 'Open history' found in page HTML")
            else:
                print("✗ 'Open history' NOT found in page HTML")
            
            # Scroll to see if more elements appear
            print("\n" + "=" * 80)
            print("STEP 10: Scroll page and check for dynamic elements")
            print("=" * 80)
            await page.evaluate("window.scrollBy(0, window.innerHeight)")
            await page.wait_for_timeout(1000)
            
            scroll_buttons = await page.query_selector_all("button[aria-label='Open history']")
            print(f"Buttons with aria-label='Open history' after scroll: {len(scroll_buttons)}")
            
            # Take another screenshot after scroll
            await page.screenshot(path="/tmp/02_home_page_scrolled.png")
            print("✓ Screenshot 2: Home page after scroll")
            
            print("\n" + "=" * 80)
            print("CONCLUSION")
            print("=" * 80)
            if len(open_history) > 0:
                print("✓ Quick Chat arrow IS available on home page")
            else:
                print("✗ Quick Chat arrow is NOT available on home page")
                print("  - The feature file expects Quick Chat on home page")
                print("  - But the button does not exist")
                print("  - Possible causes:")
                print("    1. Quick Chat feature not enabled in environment")
                print("    2. User not logged in (login needed)")
                print("    3. Feature only available after creating/resuming a plan")
                print("    4. Locator needs updating to find the actual element")
                print("    5. Element is in a different component (e.g., sidebar, modal)")
            
        finally:
            await browser.close()


if __name__ == "__main__":
    asyncio.run(debug_home_page())
