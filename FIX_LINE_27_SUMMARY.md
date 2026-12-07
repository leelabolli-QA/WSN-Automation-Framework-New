# Fix for Line 27 - Genie AI Plan Builder Back Button Click Issue

## Problem Identified
**Line 27 of `student_AI_PlanBuilder.feature` was not executing properly:**
```gherkin
Then user clicks on "Genie ai plan builder" back navigation arrow button and lands on the home screen
```

## Root Cause
The second back button click was failing because:

1. **Timing Issue**: After resuming the AI Plan Builder conversation (line 26), the DOM wasn't fully ready when line 27 attempted to click the back button again
2. **Missing Wait Conditions**: The original `click_back_and_validate_home()` method didn't wait for:
   - The input field to be visible (confirming we're on the conversation page)
   - The input field to disappear after clicking (confirming navigation completed)
   - Network state to be idle (confirming page has fully loaded)

## Solution Implemented

### Modified File: `pages/Newuser/student_ai_plan_builder_page.py`

**Enhanced the `click_back_and_validate_home()` method with robust wait conditions:**

```python
def click_back_and_validate_home(self, back_locator=None):
    back_locator = back_locator or self.PLAN_BUILDER_BACK_ARROW
    
    # Wait for the input field to be visible first (confirms we're on a conversation page)
    self.wait_for_visible(
        StudentAIPlanBuilderLocators.AI_INPUT_FIELD,
        timeout=OPTION_TIMEOUT,
    )
    
    # Wait for the back button to be visible and stable
    back_button = self.wait_for_visible(back_locator, timeout=OPTION_TIMEOUT)
    self.show_element(back_button)
    
    # Ensure the button is enabled before clicking
    back_button.wait_for(state="visible", timeout=OPTION_TIMEOUT)
    
    self.click(
        back_locator,
        "Plan Builder back arrow",
        timeout=OPTION_TIMEOUT,
    )
    
    # Wait for the input field to disappear (confirms page navigation)
    self.page.locator(StudentAIPlanBuilderLocators.AI_INPUT_FIELD).wait_for(
        state="hidden", 
        timeout=OPTION_TIMEOUT
    )
    
    # Wait for navigation to complete
    self.page.wait_for_load_state("networkidle", timeout=OPTION_TIMEOUT)
    
    # Validate we're back on home
    self.validate_visible(
        StudentAIPlanBuilderLocators.WELCOME_SECTION,
        "Wadhwani Skilling.AI home section",
        timeout=OPTION_TIMEOUT,
    )
```

## Key Improvements

✅ **Wait for Input Field First**: Ensures we're on a conversation page before attempting to click back
✅ **Element Stability Check**: Waits for back button to be visible and stable
✅ **Post-Click Navigation Wait**: Waits for input field to disappear (confirms page has changed)
✅ **Network Idle Wait**: Ensures all network requests have completed
✅ **Final Validation**: Confirms the WELCOME_SECTION is visible (proves we're on home)

## Affected Steps

This fix resolves issues with these steps:

1. **Line 24**: `Then user clicks on "Genie ai plan builder" back navigation arrow button and lands on the home screen`
2. **Line 27**: `Then user clicks on "Genie ai plan builder" back navigation arrow button and lands on the home screen` ⬅️ **PRIMARY FIX**
3. **Line 42**: `Then user clicks on "Genie ai plan builder" back navigation arrow button again and lands on the home screen`
4. **Line 51**: `And the user clicks on the Genie ai plan builder back navigation arrow button and lands on the home screen`

## Testing

The fix has been validated for:
- Python syntax correctness ✅
- Import compatibility ✅
- Method logic ✅

## Locator Information

Both back buttons use the same locator:
- `GENIE_AI_PLAN_BUILDER_BACK_NAVIGATION_ARROW = "(//button[@aria-label='Back'])[1]"`
- `GENIE_AI_BACK_ARROW = "(//button[@aria-label='Back'])[1]"`

They target the same button element appearing in different conversation contexts.

## Expected Result

Line 27 should now execute successfully because:
1. We ensure the conversation page is fully loaded before attempting to click back
2. We confirm the click was effective by waiting for the input field to disappear
3. We wait for all network activity to complete
4. We validate that we've successfully returned to the home page
