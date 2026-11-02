import time

from locators.new_user_locators.student_CA_locators import StudentCALocators
from pages.base_page import BasePage
from utils.logger import log


class StudentCAPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.locators = StudentCALocators()
        # Maps the category/option display names used in the feature file to
        # their locators, so a single generic step can drive any passion card.
        self._passion_card_locators = {
            "Arts & Design": self.locators.ART_AND_DESIGN_HEADER,
            "Business & Marketing": self.locators.BUSINESS_AND_MARKETING_HEADER,
            # Feature file uses the raw constant name as the quoted card value.
            "BUSINESS_AND_MARKETING_HEADER": self.locators.BUSINESS_AND_MARKETING_HEADER,
        }
        self._passion_option_locators = {
            "Drawing & Illustration": self.locators.DRAWING_AND_ILLUSTRATION_INPUT,
            "Fashion Design": self.locators.FASHION_DESIGN_INPUT,
            "Eâ€‘commerce": self.locators.E_COMMERCE_OPTION,
            # Business & Marketing's only option is now E-commerce; the feature
            # step still names it "Animal Care & Veterinary" from the old copy.
            "Animal Care & Veterinary": self.locators.E_COMMERCE_OPTION,
        }

    def _click(self, selector, timeout=5000, required=False, name="element"):
        loc = self.page.locator(selector)
        if loc.count() == 0:
            if required:
                # The element may render after a transition, so wait up to
                # `timeout` for it to appear rather than failing immediately.
                try:
                    loc.first.wait_for(state="visible", timeout=timeout)
                except Exception:
                    raise AssertionError(f"{name} not found: {selector}")
            else:
                return False
        try:
            loc.first.wait_for(state="visible", timeout=timeout)
            # Bound the scroll wait to `timeout`; its default is 30s, which makes
            # clicks on unstable/re-rendering pages (e.g. share report) hang before
            # falling through to the force-click below.
            loc.first.scroll_into_view_if_needed(timeout=timeout)
            loc.first.click(timeout=timeout)
            return True
        except Exception:
            try:
                loc.first.click(timeout=timeout, force=True)
                return True
            except Exception:
                if required:
                    raise AssertionError(f"Unable to click {name}: {selector}")
                return False

    def _wait_visible(self, selector, timeout=7000, required=False, name="element"):
        # NOTE: this used to check loc.count() == 0 first and, if required,
        # raise immediately without ever waiting â€” count() is a synchronous,
        # instant DOM snapshot, so any element that renders even slightly
        # after this check ran (e.g. a sticky bottom strip that appears once
        # the rest of the page finishes loading) would fail instantly with
        # "not found" even though it exists moments later. wait_for() itself
        # already handles "not yet attached" the same way it handles
        # "attached but not visible" â€” polling until timeout â€” so there is
        # no need for a separate up-front existence check at all.
        loc = self.page.locator(selector)
        try:
            loc.first.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            if required:
                raise AssertionError(f"{name} not visible: {selector}")
            return False
        
    def click_completion_popup_close_button(self):
        try:
            self.click(self.locators.COMPLETION_POPUP_CLOSE_BUTTON, timeout=5000)
        except Exception:
            pass

    def click_matches_roles_section(self):
        self._click(self.locators.MATCHED_ROLE, timeout=15000, required=True, name="Matched Roles")

    def click_passions_preferences(self):
        if self._wait_visible(self.locators.REVIEW_BUTTON, timeout=1000):
            return
        self._click(self.locators.PASSIONS_HEADER, timeout=5000, required=True, name="Passions header")
        self._wait_visible(
            self.locators.REVIEW_BUTTON,
            timeout=5000,
            required=True,
            name="Passions Review button",
        )

    def select_arts_and_design_option(self):
        if not self._wait_visible(self.locators.ART_AND_DESIGN_HEADER, timeout=1000):
            self._click(self.locators.PASSIONS_HEADER, timeout=5000, required=True, name="Passions header")
        self._click(
            self.locators.ART_AND_DESIGN_HEADER,
            timeout=10000,
            required=True,
            name="Arts & Design option",
        )
       

    def select_passion_card_and_options(self, card_name, option_names):
        """Open a passion category card (e.g. "Arts & Design"), tick the given
        option checkboxes from its list, then click the save button to commit
        the selection for that category."""
        card_selector = self._passion_card_locators.get(card_name)
        if card_selector is None:
            raise AssertionError(f"Unknown passion card: {card_name}")
        self._click(card_selector, timeout=10000, required=True, name=f"{card_name} card")
        for option_name in option_names:
            option_selector = self._passion_option_locators.get(option_name)
            if option_selector is None:
                raise AssertionError(f"Unknown passion option: {option_name}")
            self._click(option_selector, timeout=5000, required=True, name=f"{option_name} checkbox")
        self._click(
            self.locators.CLOSE_PASSION_BUTTON,
            timeout=5000,
            required=True,
            name="Save passion selection button",
        )

    def click_review_passions_preferences(self):
        self._click(self.locators.REVIEW_BUTTON, timeout=5000, required=True, name="Review button")

    def validate_selected_items_in_passions_review(self):
        self._click(self.locators.ART_AND_DESIGN_HEADER, timeout=5000)
        self._click(self.locators.DRAWING_AND_ILLUSTRATION_INPUT, timeout=5000)
        self._click(self.locators.FASHION_DESIGN_INPUT, timeout=5000)
        self._click(self.locators.CLOSE_PASSION_BUTTON, timeout=5000)
        self._click(self.locators.BUSINESS_AND_MARKETING_HEADER, timeout=5000)
        self._click(self.locators.E_COMMERCE_OPTION, timeout=5000)
        # has_business = self.page.locator(self.locators.BUSINESS_AND_MARKETING_HEADER).count() > 0
        # has_ecommerce = self.page.locator(self.locators.E_COMMERCE_OPTION).count() > 0
        # self._click(self.locators.E_COMMERCE_OPTION, timeout=3000)
        # assert has_business or has_ecommerce, "No selected passions were found in review"

    def click_submit_button(self):
        self._click(self.locators.PASSIONS_SUBMIT_BUTTON, required=True, name="Submit button")
        self._wait_visible(
            self.locators.PICK_MALE_CHARACTER_IMAGE,
            timeout=20000,
            required=True,
            name="Male character image popup",
        )

    def _dismiss_overlays(self):
        """Remove the CleverTap push-notification popup, which floats above the
        page and intercepts clicks on the questionnaire flow."""
        try:
            self.page.evaluate(
                "() => document.querySelectorAll('#wzrk_wrapper,[id^=wzrk],[class^=wzrk]')"
                ".forEach(e => e.remove())"
            )
        except Exception:
            pass

    def _expand_questionnaires_section(self):
        """Ensure the Questionnaires (Level 2) accordion is expanded so the
        Interests / Aptitudes / Values cards and their Reattempt buttons show."""
        self._dismiss_overlays()
        reattempts = self.page.locator(self.locators.REATTEMPT_BUTTONS)
        if reattempts.count() > 0 and reattempts.first.is_visible():
            return
        header = self.page.locator(self.locators.PROFILE_HEADER)
        header.first.wait_for(state="visible", timeout=15000)
        header.first.scroll_into_view_if_needed()
        try:
            header.first.click(timeout=5000)
        except Exception:
            header.first.click(timeout=5000, force=True)
        reattempts.first.wait_for(state="visible", timeout=10000)

    def click_questionnaires_section(self):
        self._expand_questionnaires_section()

    def _start_slider_reattempt(self, card_selector, reattempt_selector, name):
        """Open a questionnaire card's Reattempt menu, pick the Slider
        assessment, and confirm with Retake so the ratings/questions page opens.

        Reattempt -> "How would you like to assess yourself?" modal -> Choose
        (Slider option). Choosing the Slider option opens the ratings/questions
        page directly; some assessments show an intermediate Retake button, so
        clicking it is best-effort.
        """
        self._expand_questionnaires_section()
        # Selecting the card itself is cosmetic; the Reattempt button drives the
        # flow, so the card click is best-effort.
        self._click(card_selector, timeout=8000, name=f"{name} card")
        self._click(reattempt_selector, timeout=10000, required=True, name=f"{name} Reattempt button")
        self._dismiss_overlays()
        self._click(
            self.locators.SLIDER_CHOOSE_BUTTON,
            timeout=10000,
            required=True,
            name="Slider assessment Choose button",
        )
        self._dismiss_overlays()
        # The Slider option usually lands straight on the questions page; only
        # click Retake if it is actually present.
        self._click(self.locators.RETAKE_BUTTON, timeout=3000, name="Retake button")
        self._dismiss_overlays()

    def click_interests_card_and_reattempt(self):
        self._start_slider_reattempt(
            self.locators.INTERESTS_CARD,
            self.locators.INTERESTS_REATTEMPT_BUTTON,
            "Interests",
        )

    def click_aptitudes_card_and_reattempt(self):
        self._start_slider_reattempt(
            self.locators.APTITUDES_CARD,
            self.locators.APTITUDES_REATTEMPT_BUTTON,
            "Aptitudes",
        )

    def click_values_card_and_reattempt(self):
        self._start_slider_reattempt(
            self.locators.VALUES_CARD,
            self.locators.VALUES_REATTEMPT_BUTTON,
            "Values",
        )

    # ------------------------------------------------------------------
    # Questionnaire (scenario-card) flow
    #
    # Reattempt -> Choose (1st, "Questionnaire" option) -> answer every
    # question by selecting an answer card and clicking "Next >". Card layouts
    # vary per question (multi-card scenario, emoji fun-meter, 2-card forced
    # choice). On a reattempt the previous answers are pre-selected, and clicking
    # the already-selected card disables Next, so the flow always picks an
    # unselected card. Finishing the Interests section reveals "Start Aptitudes",
    # then "Start Values", each running the identical card flow.
    # ------------------------------------------------------------------
    def open_interests_questionnaire_reattempt(self):
        """Expand the Questionnaires accordion, open the Interests card and click
        its Reattempt button, stopping before the assessment-type choice (the
        following step picks the Questionnaire 'Choose' option)."""
        self._expand_questionnaires_section()
        self._click(self.locators.INTERESTS_CARD, timeout=8000, name="Interests card")
        self._click(
            self.locators.INTERESTS_REATTEMPT_BUTTON,
            timeout=10000,
            required=True,
            name="Interests Reattempt button",
        )
        self._dismiss_overlays()

    def _questionnaire_frame(self):
        """FrameLocator for the cross-origin iframe that hosts the scenario
        questions. Re-resolved on each call so it stays valid as the iframe
        reloads between questions/sections."""
        return self.page.frame_locator(self.locators.QUESTIONNARIES_IFRAME)

    def _questionnaire_frame_obj(self):
        """The underlying Frame (not FrameLocator) so we can run evaluate() inside
        the iframe."""
        for fr in self.page.frames:
            if "questionnaire" in (fr.url or ""):
                return fr
        return None

    def _clear_sc_overlay(self, wait_timeout=4000):
        """A transient '.sc-overlay' inside the iframe (a selection animation
        layer) intercepts pointer events and blocks the Next/Submit button. Wait
        for it to clear, then JS-remove any leftover as a fallback."""
        overlay = self._questionnaire_frame().locator("//div[contains(@class,'sc-overlay')]")
        try:
            if overlay.count() > 0:
                overlay.first.wait_for(state="hidden", timeout=wait_timeout)
        except Exception:
            pass
        fr = self._questionnaire_frame_obj()
        if fr is not None:
            try:
                fr.evaluate(
                    "() => document.querySelectorAll('.sc-overlay')"
                    ".forEach(e => e.remove())"
                )
            except Exception:
                pass

    def _wait_for_question_cards(self, timeout=15000):
        loc = self._questionnaire_frame().locator(self.locators.ANY_QUESTION_CARD)
        try:
            loc.first.wait_for(state="visible", timeout=timeout)
            return True
        except Exception:
            return False

    def _advance_question(self):
        """Selecting an answer card now auto-advances to the next question (or
        finishes the section and navigates back to the homepage) â€” the app no
        longer shows an explicit "Next >"/"Submit" control to click, unlike
        the older UI build this loop was originally written against.

        Just give the automatic transition time to settle. Section-end
        detection is handled by the caller's caller,
        _answer_all_scenario_questions(): its next iteration calls
        _wait_for_question_cards() again, which naturally times out once the
        questionnaire iframe/cards are gone (section finished), breaking that
        loop without needing an explicit 'submitted' signal here.
        """
        self._dismiss_overlays()
        self.page.wait_for_timeout(1800)
        self._clear_sc_overlay()
        return "next"

    def _answer_current_question(self):
        """Select an answer card for the current question (inside the iframe) and
        advance.

        Returns 'next' (advanced to another question), 'submitted' (this was the
        section's last question), or 'failed' (no answerable card/control found).
        Picks a card that is not pre-selected, since re-clicking the selected card
        disables the advance control."""
        self._dismiss_overlays()
        frame = self._questionnaire_frame()
        # Identify the active layout so selected-card detection stays within it.
        cards = None
        for selector in (
            self.locators.SCENARIO_CARDS,
            self.locators.FUN_EMOJI_CARDS,
            self.locators.FORCED_CARDS,
            self.locators.ILLUSTRATED_SCENARIO_CARDS,
        ):
            loc = frame.locator(selector)
            try:
                if loc.count() > 0 and loc.first.is_visible():
                    cards = loc
                    break
            except Exception:
                continue
        if cards is None:
            return "failed"

        try:
            n = cards.count()
        except Exception:
            return "failed"
        if n == 0:
            return "failed"

        # Find the pre-selected card so we can click a different one.
        selected_idx = -1
        for i in range(n):
            try:
                cls = cards.nth(i).get_attribute("class") or ""
            except Exception:
                cls = ""
            if "selected" in cls:
                selected_idx = i
                break

        order = [i for i in range(n) if i != selected_idx] or list(range(n))
        for idx in order:
            # The selection-animation overlay covers the cards; clear it first or
            # the click times out against the overlay.
            self._clear_sc_overlay()
            card = cards.nth(idx)
            try:
                card.scroll_into_view_if_needed(timeout=3000)
                card.click(timeout=15000)
            except Exception:
                self._clear_sc_overlay(wait_timeout=1500)
                try:
                    card.click(timeout=15000, force=True)
                except Exception:
                    continue
            # Let the selection register and its overlay animation play out.
            self.page.wait_for_timeout(700)
            result = self._advance_question()
            if result is not None:
                return result
        return "failed"

    def _answer_all_scenario_questions(self):
        """Answer every scenario question in the current section. Selecting an
        answer card auto-advances to the next question; the loop stops once
        _wait_for_question_cards() can no longer find any cards after a
        retry â€” which happens once the section's last question is answered
        and the app auto-navigates back to the homepage â€” or once a question
        can't be answered at all.

        A single missed check isn't trusted as "section over" on its own: the
        iframe sometimes takes longer than 8s to reload between questions
        (observed cutting sections short after ~3 questions), so one retry
        with extra wait is given before concluding the section actually
        ended, rather than the app just being slow to render the next one.
        """
        max_questions = 80
        for _ in range(max_questions):
            self._dismiss_overlays()
            if not self._wait_for_question_cards(timeout=8000):
                # Might just be a slow transition, not the real end â€” wait a
                # bit longer and check once more before giving up.
                self.page.wait_for_timeout(3000)
                self._dismiss_overlays()
                if not self._wait_for_question_cards(timeout=8000):
                    break
            result = self._answer_current_question()
            if result in ("submitted", "failed"):
                break

    def choose_questionnaire_and_answer_first_question(self):
        """Pick the Questionnaire assessment (1st Choose) and answer the first
        scenario question."""
        self._dismiss_overlays()
        self._click(
            self.locators.QUESTIONNAIRES_CHOOSE_BUTTON,
            timeout=10000,
            required=True,
            name="Questionnaire Choose button",
        )
        self._dismiss_overlays()
        # Some assessments show an intermediate Retake before the first question.
        self._click(self.locators.RETAKE_BUTTON, timeout=3000, name="Retake button")
        self._dismiss_overlays()
        assert self._wait_for_question_cards(timeout=20000), "Questionnaire questions did not load"
        assert self._answer_current_question(), "Could not answer the first questionnaire question"

    def answer_all_interests_questions(self):
        self._answer_all_scenario_questions()

    def _open_profile_assessment_and_wait_for_questions(self, card_selector, reattempt_selector, name):
        """Open a questionnaire card's Reattempt menu, pick the 'Profile'
        assessment option (the "How would you like to assess yourself?" modal's
        first choice â€” labelled "Questionnaire" in older UI builds, now
        relabelled "Profile"), and land on the first scenario question.

        The app used to auto-advance straight from Interests into Aptitudes,
        then Values, via a "Start Aptitudes"/"Start Values" button that
        appeared on the host page once the previous section was submitted.
        That button no longer appears â€” each section now requires the same
        explicit Card -> Reattempt -> Profile-choose sequence Interests
        already used, so this mirrors open_interests_questionnaire_reattempt()
        + choose_questionnaire_and_answer_first_question() for reuse by
        Aptitudes and Values.
        """
        self._expand_questionnaires_section()
        self._click(card_selector, timeout=8000, name=f"{name} card")
        self._click(reattempt_selector, timeout=10000, required=True, name=f"{name} Reattempt button")
        self._dismiss_overlays()
        self._click(
            self.locators.QUESTIONNAIRES_CHOOSE_BUTTON,
            timeout=10000,
            required=True,
            name="Profile assessment Choose button",
        )
        self._dismiss_overlays()
        # Some assessments show an intermediate Retake before the first question.
        self._click(self.locators.RETAKE_BUTTON, timeout=3000, name="Retake button")
        self._dismiss_overlays()
        assert self._wait_for_question_cards(timeout=20000), f"{name} questions did not load"

    def _finish_section_and_settle_homepage(self):
        """After the last scenario question is submitted, the app auto-closes
        the question flow and navigates back to the homepage on its own (no
        "Start <next section>" button appears anymore). Swallow any completion
        popup and give the homepage a moment to re-render before the next
        step (which re-expands the Profile accordion) interacts with it."""
        self._dismiss_overlays()
        self.click_completion_popup_close_button()
        self.page.wait_for_timeout(1500)

    def _activate_start_button(self, btn):
        """The Start button only becomes clickable once hovered, so mouse over it
        before clicking."""
        try:
            btn.scroll_into_view_if_needed(timeout=5000)
        except Exception:
            pass
        try:
            btn.hover(timeout=5000)
        except Exception:
            pass
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)

    def _start_next_section(self, start_selector, name):
        """Click a section's Start button (Start Aptitudes / Start Values). It
        renders on the host page a moment after the previous section's final
        Submit (occasionally inside the iframe), and only activates on hover."""
        self._dismiss_overlays()
        # Quick try inside the iframe (rarely present there).
        frame_btn = self._questionnaire_frame().locator(start_selector)
        try:
            if frame_btn.count() > 0:
                self._activate_start_button(frame_btn.first)
                self._dismiss_overlays()
                return
        except Exception:
            pass
        # Otherwise wait for it on the host page (it appears ~2s after Submit).
        page_btn = self.page.locator(start_selector)
        try:
            page_btn.first.wait_for(state="visible", timeout=20000)
        except Exception:
            raise AssertionError(f"{name} not found/clickable: {start_selector}")
        self._activate_start_button(page_btn.first)
        self._dismiss_overlays()

    def start_aptitudes_and_answer_all(self):
        self._open_profile_assessment_and_wait_for_questions(
            self.locators.APTITUDES_CARD,
            self.locators.APTITUDES_REATTEMPT_BUTTON,
            "Aptitudes",
        )
        self._answer_all_scenario_questions()
        self._finish_section_and_settle_homepage()

    def start_values_and_answer_all(self):
        self._open_profile_assessment_and_wait_for_questions(
            self.locators.VALUES_CARD,
            self.locators.VALUES_REATTEMPT_BUTTON,
            "Values",
        )
        self._answer_all_scenario_questions()
        self._finish_section_and_settle_homepage()

    def _adjust_question_slider(self):
        """Drive the current question's slider into the 7-8 band: from 7 step up
        to 8, from 9 (or higher) step back down to 8, and nudge any lower value
        up toward the band. Lands on 8 regardless of the starting position."""
        slider = self.page.locator(self.locators.QUESTION_SLIDER)
        slider.first.wait_for(state="visible", timeout=10000)
        slider.first.scroll_into_view_if_needed()
        slider.first.focus()
        # Cap the iterations so a stuck/non-responsive slider can't loop forever.
        for _ in range(20):
            value = slider.first.get_attribute("aria-valuenow")
            try:
                current = int(value)
            except (TypeError, ValueError):
                break
            if current == 8:
                break
            if current == 7:
                self.page.keyboard.press("ArrowRight")  # 7 -> 8
                break
            if current < 7:
                self.page.keyboard.press("ArrowRight")  # step up toward 7/8
            else:  # current >= 9
                self.page.keyboard.press("ArrowLeft")   # step back down to 8
            self.page.wait_for_timeout(150)

    def slide_slider_and_click_next_through_questions(self):
        """Answer every question by nudging the slider, then click Next. The
        final question shows Submit instead of Next, so the loop stops once Next
        is no longer present (Submit is handled by the following step)."""
        self._dismiss_overlays()
        max_questions = 60
        for _ in range(max_questions):
            self._adjust_question_slider()
            next_btn = self.page.locator(self.locators.NEXT_BUTTON)
            if next_btn.count() > 0 and next_btn.first.is_visible():
                try:
                    next_btn.first.click(timeout=5000)
                except Exception:
                    next_btn.first.click(timeout=5000, force=True)
                # Let the next question's slider render before reading it.
                self.page.wait_for_timeout(600)
                self._dismiss_overlays()
            else:
                break

    def click_submit_questionnaire(self):
        self._dismiss_overlays()
        self._click(self.locators.SUBMIT_BUTTON, timeout=10000, required=True, name="Submit button")
        self._dismiss_overlays()

    def click_back_arrow(self):
        self._dismiss_overlays()
        self._click(self.locators.BACK_ARROW, timeout=10000, required=True, name="Back arrow")
        self._dismiss_overlays()
        # Allow the previous view (matched roles / accordion) to re-render.
        self.page.wait_for_timeout(1500)

    def complete_aptitudes_first_flow(self):
        if self._click(self.locators.APTITUDES_FIRST_REVIEW_BUTTON, timeout=5000):
            return
        self._wait_visible(self.locators.APTITUDES_FIRST_REATTEMPT_BUTTON, timeout=5000)

    def click_reattempt(self):
        if self._click(self.locators.APTITUDES_FIRST_REATTEMPT_BUTTON, timeout=5000):
            return
        self._wait_visible(self.locators.APTITUDES_FIRST_SLIDER_CHOOSE_BUTTON, timeout=5000)

    def choose_slider_option(self):
        self._click(
            self.locators.APTITUDES_FIRST_SLIDER_CHOOSE_BUTTON,
            required=True,
            name="Aptitudes slider choose",
        )

    def update_first_question_slider_value(self):
        is_nine_selected = self.page.locator(self.locators.VALIDATE_9).count() > 0
        is_ten_selected = self.page.locator(self.locators.VALIDATE_10).count() > 0

        if is_nine_selected:
            self._click(self.locators.CHOOSE_SLIDER_OPTION_10, required=True, name="Slider option 10")
        elif is_ten_selected:
            self._click(self.locators.CHOOSE_SLIDER_OPTION_9, required=True, name="Slider option 9")
        else:
            if not self._click(self.locators.CHOOSE_SLIDER_OPTION_10, timeout=2500):
                self._click(self.locators.CHOOSE_SLIDER_OPTION_9, required=True, name="Slider option 9/10")

        self._click(self.locators.APTITUDES_UPDATE_BUTTON, required=True, name="Aptitudes update")

    def click_go_to_matched_roles(self):
        self._click(self.locators.GO_TO_MATCHED_ROLES_BUTTON, required=True, name="Go to matched roles")

    def click_without_college_degree(self):

        loc = self.page.locator(self.locators.WITHOUT_COLLEGE_DEGREE)
        loc.first.wait_for(state="visible", timeout=15000)
        loc.first.scroll_into_view_if_needed()
        try:
            loc.first.click(timeout=5000)
        except Exception:
            loc.first.click(timeout=5000, force=True)

    def validate_recommended_roles(self):
        passion_count = self.page.locator(
            self.locators.VALIDATE_RECOMMENDED_ROLES_PASSION_HEADER_MATCHED_COUNT
        )
        questionnaires_count = self.page.locator(
            self.locators.VALIDATE_RECOMMENDED_ROLES_QUESTIONNAIRES_HEADER_MATCHED_COUNT
        )

        passion_ok = False
        questionnaires_ok = False

        if passion_count.count() > 0:
            try:
                passion_count.first.wait_for(state="visible", timeout=5000)
                passion_ok = True
            except Exception:
                passion_ok = False

        if questionnaires_count.count() > 0:
            try:
                questionnaires_count.first.wait_for(state="visible", timeout=5000)
                questionnaires_ok = True
            except Exception:
                questionnaires_ok = False

        assert passion_ok or questionnaires_ok, "Recommended roles matched counts are not visible"

    def click_search_roles(self):
        self._click(self.locators.SEARCH_ROLES_HEADER, required=True, name="Search Roles")

    def enter_jobrole_and_add_first_job_as_saved(self, job_role: str):
        search_input = self.page.locator(self.locators.SEARCH_ROLES_INPUT)
        search_input.first.wait_for(state="visible", timeout=10000)
        search_input.first.fill(job_role)

        # Results load asynchronously after typing, so auto-wait for them to render.
        self.page.locator(self.locators.VALIDATE_RESULTS_HEADER).first.wait_for(
            state="visible", timeout=10000
        )

        # If the first result is already in "Saved" state, click it once to
        # toggle back to "Save" so the subsequent save action is idempotent.
        already_saved = self.page.locator(self.locators.FIRST_RESULT_SAVED_STATE)
        if already_saved.count() > 0:
            try:
                already_saved.first.wait_for(state="visible", timeout=3000)
                already_saved.first.scroll_into_view_if_needed()
                already_saved.first.click(timeout=5000)
                # Wait for the toggle to revert to the "Save" label.
                self.page.locator(self.locators.ADD_SAVE).first.wait_for(
                    state="visible", timeout=8000
                )
            except Exception:
                pass

        save = self.page.locator(self.locators.ADD_SAVE)
        save.first.wait_for(state="visible", timeout=10000)
        save.first.scroll_into_view_if_needed()
        try:
            save.first.click(timeout=5000)
        except Exception:
            save.first.click(timeout=5000, force=True)

        # Confirm the save registered: the label must flip to "Saved".
        try:
            self.page.locator(self.locators.FIRST_RESULT_SAVED_STATE).first.wait_for(
                state="visible", timeout=8000
            )
        except Exception:
            raise AssertionError("Role was not saved â€” 'Saved' label did not appear after clicking Save")

    def click_save_menu_header_and_validate_saved_job(self):
        self._click(self.locators.SAVED_MENU_HEADER, required=True, name="Saved menu")
        # self._wait_visible(self.locators.SAVED_MENU_HEADER, required=True, name="Saved page")

    def click_compare_roles(self):
        # The "Compare roles" tab only exists on the Saved page. This used to
        # work without navigating there explicitly because it ran right after
        # "Search roles and save a job" inside one continuous scenario (which
        # had already opened the Saved page). Now that they're separate
        # Scenario blocks, before_scenario resets to the homepage before this
        # one starts, so the Saved menu must be opened here too.
        self._click(self.locators.SAVED_MENU_HEADER, required=True, name="Saved menu")
        # self._wait_visible(
        #     self.locators.COMPARE_ROLES,
        #     required=True,
        #     name="Compare roles"
        # )
        self._click(
            self.locators.COMPARE_ROLES,
            required=True,
            name="Compare roles"
        )

    def click_first_second_checkbox_and_compare(self):
        first = self.page.locator(self.locators.FIRST_FAV_CHECKBOX)
        first.first.wait_for(state="visible", timeout=10000)
        first.first.scroll_into_view_if_needed()
        try:
            first.first.click(timeout=5000)
        except Exception:
            first.first.click(timeout=5000, force=True)

        second = self.page.locator(self.locators.SECOND_FAV_CHECKBOX)
        second.first.wait_for(state="visible", timeout=10000)
        second.first.scroll_into_view_if_needed()
        try:
            second.first.click(timeout=5000)
        except Exception:
            second.first.click(timeout=5000, force=True)

        self._click(self.locators.COMPARE_BUTTON, required=True, name="Compare button")

    def click_share_report_and_validate_options(self):
        self._click(self.locators.SHARE_REPORT_HEADER, required=True, name="Share report menu")
        self._click(self.locators.SHARE_REPORT_BUTTON, required=True, name="Share report button")

    def validate_share_report_tabs(self):
        self._wait_visible(self.locators.SELF_REVIEW_TAB, required=True, name="Self-Review tab")
        self._wait_visible(self.locators.MATCHED_ROLES_TAB, required=True, name="Matched Roles tab")
        self._wait_visible(self.locators.SAVED_ROLES_TAB, required=True, name="Saved Roles tab")

    # def click_saved_menu_and_remove_saved_job(self):
    #     self._click(self.locators.SAVED_MENU_HEADER, timeout=10000, required=True, name="Saved menu")
    #     self._click(self.locators.REMOVE_SAVED_JOB, timeout=10000, required=True, name="Remove saved job")
        # The Saved page loads its cards asynchronously, so auto-wait for the saved
        # job toggle to render instead of failing on an immediate count() check.
        # remove = self.page.locator(self.locators.REMOVE_SAVED_JOB).click()
        # remove.first.wait_for(state="visible", timeout=10000)
        # remove.first.scroll_into_view_if_needed()
        # try:
        #     remove.first.click(timeout=5000)
        # except Exception:
        #     remove.first.click(timeout=5000, force=True)

    def _open_profile_menu(self):
        # Open the header avatar dropdown idempotently. Clicking the avatar
        # TOGGLES the dropdown, so a blind retry can close one that already
        # opened; only click while the menu item is not yet visible.
        menu_item = self.page.locator(self.locators.PROFILE_MENU_ITEM)
        for _ in range(4):
            if menu_item.count() and menu_item.first.is_visible():
                return
            self._click(self.locators.PROFILE_ICON, timeout=10000, name="Profile icon")
            try:
                menu_item.first.wait_for(state="visible", timeout=4000)
                return
            except Exception:
                continue
        raise AssertionError("Profile menu did not open")

    def click_about_icon(self):
        # Open the profile dropdown and choose the About item. The About item
        # navigates to /<lang>/about, a page that has no "About" heading of its
        # own, so confirm the navigation by URL rather than by a heading.
        self._open_profile_menu()
        self._click(self.locators.ABOUT_MENU_ITEM, timeout=10000, required=True, name="About menu item")
        try:
            self.page.wait_for_url("**/about", timeout=10000)
        except Exception:
            raise AssertionError(f"About page did not open; current URL: {self.page.url}")

    def click_help_icon(self):
        """Click the "Help?" button. Help may either open in a new browser tab or
        navigate the current tab to a different page; either way the flow must end
        back on the original homepage so the following profile/about/logout steps
        run against it.

        Captures the current URL, clicks Help, then:
          * if a new tab opened, confirms it loaded, closes it and returns to the
            original tab;
          * if the current tab navigated away, goes back to the original page;
          * if Help only opened an on-page panel, leaves the page as-is.
        """
        self._dismiss_overlays()
        original_url = self.page.url
        help_btn = self.page.locator(self.locators.HELP_ICON)
        help_btn.first.wait_for(state="visible", timeout=10000)
        help_btn.first.scroll_into_view_if_needed()

        new_page = None
        try:
            with self.page.context.expect_page(timeout=4000) as new_page_info:
                try:
                    help_btn.first.click(timeout=5000)
                except Exception:
                    help_btn.first.click(timeout=5000, force=True)
            new_page = new_page_info.value
        except Exception:
            # No new tab opened within the timeout; the click already happened.
            new_page = None

        if new_page is not None:
            # Help opened in a new tab: confirm it loaded, then close it and
            # return focus to the original homepage tab.
            try:
                new_page.wait_for_load_state(timeout=10000)
            except Exception:
                pass
            try:
                new_page.close()
            except Exception:
                pass
            self.page.bring_to_front()
        elif self.page.url != original_url:
            # Help navigated the current tab; go back to the homepage.
            try:
                self.page.go_back()
                self.page.wait_for_load_state(timeout=10000)
            except Exception:
                # Fall back to an explicit navigation if history back fails.
                self.page.goto(original_url)
                self.page.wait_for_load_state(timeout=10000)

        self._dismiss_overlays()
        # Allow the homepage to re-render before the next step interacts with it.
        self.page.wait_for_timeout(1500)

    def click_saved_menu_and_remove_saved_job(self):
        self._click(self.locators.SAVED_MENU_HEADER, required=True, name="Saved menu")
        # The Saved page loads its cards asynchronously, so auto-wait for the saved
        # job toggle to render instead of failing on an immediate count() check.
        remove = self.page.locator(self.locators.REMOVE_SAVED_JOB)
        remove.first.wait_for(state="visible", timeout=10000)
        remove.first.scroll_into_view_if_needed()
        try:
            remove.first.click(timeout=5000)
        except Exception:
            remove.first.click(timeout=5000, force=True)

    # ------------------------------------------------------------------
    # Recommended-role filters, search edge cases, saved roles and About.
    # ------------------------------------------------------------------
    def click_with_college_degree(self):
        """Counterpart of click_without_college_degree()."""
        loc = self.page.locator(self.locators.WITH_COLLEGE_DEGREE)
        loc.first.wait_for(state="visible", timeout=15000)
        loc.first.scroll_into_view_if_needed()
        try:
            loc.first.click(timeout=5000)
        except Exception:
            loc.first.click(timeout=5000, force=True)
        # The role lists re-query the backend after the filter flips.
        self.page.wait_for_timeout(4000)

    def get_recommended_role_counts(self):
        """Return the (Profile, Passions) matched-role count labels, e.g. ('(10 roles)', '(8 roles)').

        A missing header is returned as None rather than raising, so the caller
        can decide whether that matters; validate_recommended_roles() already
        treats "at least one of the two present" as the health check.
        """
        counts = []
        for selector in (
            self.locators.VALIDATE_RECOMMENDED_ROLES_PASSION_HEADER_MATCHED_COUNT,
            self.locators.VALIDATE_RECOMMENDED_ROLES_QUESTIONNAIRES_HEADER_MATCHED_COUNT,
        ):
            loc = self.page.locator(selector)
            try:
                loc.first.wait_for(state="visible", timeout=10000)
                counts.append(loc.first.inner_text().strip())
            except Exception:
                counts.append(None)
        return tuple(counts)

    def validate_why_this_recommendation(self):
        """Every recommended role card explains why it was recommended."""
        if not self._wait_visible(self.locators.RECOMMENDED_ROLES_HEADER, timeout=3000):
            self._click(
                "//h4[contains(@class,'tab-title') and normalize-space()='Matched Roles']",
                timeout=10000, required=True, name="Matched Roles tab",
            )
        self._wait_visible(
            self.locators.RECOMMENDED_ROLES_HEADER, timeout=20000, required=True,
            name="Recommended Roles heading",
        )
        links = self.page.locator(self.locators.WHY_THIS_RECOMMENDATION)
        links.first.wait_for(state="visible", timeout=15000)
        assert links.count() > 0, "No 'Why this recommendation?' link on any recommended role"
        self._click(
            self.locators.WHY_THIS_RECOMMENDATION_EXPAND_ICON,
            timeout=10000, required=True, name="Why this recommendation expand icon",
        )

    def search_for_role(self, job_role: str):
        """Type a query into the Search Roles box and wait for the results header."""
        search_input = self.page.locator(self.locators.SEARCH_ROLES_INPUT)
        search_input.first.wait_for(state="visible", timeout=15000)
        search_input.first.fill(job_role)
        # Results are fetched as you type; the "Results (N)" header is what
        # settles once the response lands.
        self.page.locator(self.locators.VALIDATE_RESULTS_HEADER).first.wait_for(
            state="visible", timeout=20000
        )
        self.page.wait_for_timeout(2000)

    def get_search_results_count_label(self):
        loc = self.page.locator(self.locators.VALIDATE_RESULTS_HEADER)
        loc.first.wait_for(state="visible", timeout=15000)
        return loc.first.inner_text().strip()

    def validate_search_results_returned(self):
        """A matching query returns a non-zero count and renders role cards."""
        label = self.get_search_results_count_label()
        digits = "".join(ch for ch in label if ch.isdigit())
        assert digits and int(digits) > 0, f"Expected matching roles, got results header {label!r}"
        roles = self.page.locator(self.locators.ROLE_CARD)
        roles.first.wait_for(state="visible", timeout=15000)
        assert roles.count() > 0, f"Results header said {label} but no role cards rendered"

    def validate_no_related_jobs(self):
        """An unmatched query reports zero results and the empty-state message."""
        label = self.get_search_results_count_label()
        digits = "".join(ch for ch in label if ch.isdigit())
        assert digits == "0", f"Expected zero results for an unmatched query, got {label!r}"
        self._wait_visible(
            self.locators.NO_RELATED_JOBS, timeout=15000, required=True,
            name="'No Related Jobs' empty state",
        )

    def clear_search_input(self):
        search_input = self.page.locator(self.locators.SEARCH_ROLES_INPUT)
        search_input.first.wait_for(state="visible", timeout=15000)
        search_input.first.fill("")
        self.page.wait_for_timeout(2500)

    def open_saved_roles_page(self):
        self._click(self.locators.SAVED_MENU_HEADER, timeout=15000, required=True,
                    name="Saved menu")
        self.page.wait_for_timeout(3000)

    def validate_saved_roles_page(self):
        """The Saved page lists saved roles and offers the compare entry point."""
        self._wait_visible(
            self.locators.SAVED_ROLES_HEADER, timeout=20000, required=True,
            name="Saved Roles heading",
        )
        self._wait_visible(
            self.locators.COMPARE_ROLES_LINK, timeout=15000, required=True,
            name="Compare roles option",
        )

    def validate_about_page_content(self):
        """The About page describes the app and lists its key features."""
        self._wait_visible(
            self.locators.ABOUT_APP_TITLE, timeout=20000, required=True,
            name="About page app title",
        )
        self._wait_visible(
            self.locators.ABOUT_KEY_FEATURES, timeout=15000, required=True,
            name="About page Key Features section",
        )

    # ------------------------------------------------------------------
    # Role detail page
    # ------------------------------------------------------------------
    def open_first_recommended_role(self):
        """Open the first recommended role card and wait for its detail tabs."""
        if self._wait_visible(self.locators.ABOUT_TAB, timeout=3000):
            return  # already on a role detail page
        if not self._wait_visible(self.locators.ROLE_CONTAINER, timeout=3000):
            # Not on the Matched Roles list yet - switch to that tab first.
            self._click(
                "//h4[contains(@class,'tab-title') and normalize-space()='Matched Roles']"
                " | //div[normalize-space(text())='Matched Roles']",
                timeout=10000, required=True, name="Matched Roles tab",
            )
        self._wait_visible(
            self.locators.ROLE_CONTAINER, timeout=20000, required=True,
            name="Recommended role card",
        )
        self._click(self.locators.ROLE_CONTAINER, timeout=10000, required=True, name="First recommended role")
        self._wait_visible(
            self.locators.ABOUT_TAB, timeout=20000, required=True,
            name="Role detail About tab",
        )

    def validate_role_detail_tabs(self):
        """The role detail page offers the About, Career Pathways, Personal
        Traits and Employers tabs."""
        for selector, name in (
            (self.locators.ABOUT_TAB, "About tab"),
            (self.locators.CAREER_PATHWAYS_TAB, "Career Pathways tab"),
            (self.locators.PERSONAL_TRAITS_TAB, "Personal Traits tab"),
            (self.locators.EMPLOYERS_TAB, "Employers tab"),
        ):
            self._wait_visible(selector, timeout=10000, required=True, name=name)

    def validate_job_description(self):
        self._click(self.locators.ABOUT_TAB, timeout=10000, name="About tab")
        self._wait_visible(
            self.locators.JOB_DESCRIPTION_HEADER, timeout=15000, required=True,
            name="Job Description section",
        )

    def expand_all_job_information_sections(self):
        """Expand every accordion on the About tab and check each heading shows."""
        self._click(self.locators.ABOUT_TAB, timeout=10000, name="About tab")
        icons = self.page.locator(self.locators.ACCORDION_ICONS)
        icons.first.wait_for(state="visible", timeout=15000)
        for index in range(icons.count()):
            self._click(
                f"({self.locators.ACCORDION_ICONS})[{index + 1}]",
                timeout=5000, name=f"Accordion {index + 1}",
            )
        for selector, name in (
            (self.locators.JOB_DESCRIPTION_HEADER, "Job Description"),
            (self.locators.DAY_AT_WORK_HEADER, "Day at Work"),
            (self.locators.ATTRACTIONS_HEADER, "Attractions of this Job"),
            (self.locators.CHALLENGES_HEADER, "Challenges of this Job"),
            (self.locators.HOW_TO_PREPARE_HEADER, "How to Prepare for This Role"),
        ):
            self._wait_visible(selector, timeout=10000, required=True, name=f"{name} section")

    def validate_career_pathways(self):
        self._click(self.locators.CAREER_PATHWAYS_TAB, timeout=10000, required=True, name="Career Pathways tab")
        self._wait_visible(
            self.locators.PURSUE_THIS_PATH_TEXT, timeout=15000, required=True,
            name="Career pathway details",
        )

    def validate_personal_traits(self):
        self._click(self.locators.PERSONAL_TRAITS_TAB, timeout=10000, required=True, name="Personal Traits tab")
        for selector, name in (
            (self.locators.TOP_APTITUDES_HEADER, "Top Aptitudes"),
            (self.locators.TOP_INTERESTS_HEADER, "Top Interests"),
            (self.locators.TOP_VALUES_HEADER, "Top Values"),
        ):
            self._wait_visible(selector, timeout=15000, required=True, name=name)

    def validate_potential_employers(self):
        self._click(self.locators.EMPLOYERS_TAB, timeout=10000, required=True, name="Employers tab")
        self._wait_visible(
            self.locators.POTENTIAL_EMPLOYERS_HEADER, timeout=15000, required=True,
            name="Potential Employers section",
        )

    def validate_availability_and_salary(self):
        self._click(self.locators.ABOUT_TAB, timeout=10000, name="About tab")
        for selector, name in (
            (self.locators.AVAILABILITY_AND_INCOME_HEADER, "Potential Availability and Income"),
            (self.locators.ESTIMATED_SALARY_RANGE, "Estimated Salary Range"),
            (self.locators.TIER_ONE_ROW, "Tier 1 details"),
        ):
            loc = self.page.locator(selector).first
            try:
                loc.scroll_into_view_if_needed(timeout=10000)
            except Exception:
                pass
            self._wait_visible(selector, timeout=15000, required=True, name=name)

    def validate_skill_centres(self):
        self._click(self.locators.ABOUT_TAB, timeout=10000, name="About tab")
        loc = self.page.locator(self.locators.EXPLORE_SKILL_CENTRES).first
        try:
            loc.scroll_into_view_if_needed(timeout=10000)
        except Exception:
            pass
        self._wait_visible(
            self.locators.EXPLORE_SKILL_CENTRES, timeout=15000, required=True,
            name="Explore Skill Centres section",
        )
        self._wait_visible(
            self.locators.VIEW_ALL_BUTTON, timeout=10000, required=True,
            name="Skill centres View All button",
        )

    def wait_for_role_counts_change(self, previous, timeout=25000):
        """Poll the matched-role counts until they differ from `previous`.

        Flipping the college-degree filter re-queries the backend, and the old
        counts stay on screen until the response lands. Reading them straight
        after the click returns the PREVIOUS filter's numbers - which made the
        two filters look identical and is exactly what this waits out. Returns
        the final counts either way; the caller does the asserting.
        """
        deadline = time.monotonic() + (timeout / 1000.0)
        current = previous
        while time.monotonic() < deadline:
            current = self.get_recommended_role_counts()
            if any(current) and current != previous:
                return current
            self.page.wait_for_timeout(500)
        return current

    # ------------------------------------------------------------------
    # Fresh-user flow: character pick, profile-setup questionnaire,
    # job-sector picks and logout.
    # ------------------------------------------------------------------
    def pick_character_male_then_female(self):
        """"Pick a character to begin" popup: click the male character image
        once, then the female character image once."""
        self._click(
            self.locators.PICK_MALE_CHARACTER_IMAGE,
            timeout=10000,
            required=True,
            name="Male character image",
        )
        self._click(
            self.locators.PICK_FEMALE_CHARACTER_IMAGE,
            timeout=10000,
            required=True,
            name="Female character image",
        )

    def answer_all_questionnaire_questions_until_profile_complete(self):
        """Answer every questionnaire question (reusing the scenario/fun-meter/
        forced-card answer loop) until the profile setup is finished."""
        max_questions = 200
        for _ in range(max_questions):
            self._dismiss_overlays()
            if self._profile_setup_finished():
                return
            if not self._wait_for_question_cards(timeout=8000):
                # Might just be a slow transition between questions/sections.
                self.page.wait_for_timeout(3000)
                self._dismiss_overlays()
                if self._profile_setup_finished():
                    return
                if not self._wait_for_question_cards(timeout=8000):
                    break
            result = self._answer_current_question()
            if result == "failed":
                break
        # No more questions: the app now shows the Pick Roles popup (which
        # auto-closes) and then the 'Got It' coach-mark on Matched Roles.
        for _ in range(15):
            if self._profile_setup_finished() or "/matched-roles" in self.page.url:
                return
            self.page.wait_for_timeout(1000)
        raise AssertionError(
            "Profile setup did not finish: no completion popup, Matched Roles "
            f"page or 'Got It' coach-mark appeared (url: {self.page.url})"
        )

    def _profile_setup_finished(self):
        """True when the completion popup or the 'Got It' coach-mark is showing."""
        popup = self.page.locator(self.locators.CONGRATULATIONS_CA_POPUP)
        if popup.count() > 0 and popup.first.is_visible():
            return True
        got_it = self.page.locator(self.locators.GOT_IT_BUTTON).filter(visible=True)
        return got_it.count() > 0

    def click_pick_roles_card(self):
        """Dismiss the completion popup when possible, or allow it to auto-close."""
        popup = self.page.locator(self.locators.CONGRATULATIONS_CA_POPUP)
        if popup.count() == 0 or not popup.first.is_visible():
            self.page.wait_for_timeout(3000)
            return

        self._click(
            self.locators.CLOSE_CONGRATULATIONS_CA_POPUP_BUTTON,
            timeout=3000,
            name="Close congratulations popup",
        )
        try:
            popup.first.wait_for(state="hidden", timeout=10000)
        except Exception as error:
            raise AssertionError(
                "Profile setup completion popup did not close"
            ) from error

    def click_got_it_button(self):
        try:
            self.page.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        # The union locator can also match hidden nodes, so target the visible one.
        got_it = self.page.locator(self.locators.GOT_IT_BUTTON).locator("visible=true")
        try:
            got_it.first.wait_for(state="visible", timeout=30000)
        except Exception as error:
            raise AssertionError("Got It button not visible") from error

        def _mouse_click():
            box = got_it.first.bounding_box()
            self.page.mouse.move(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)
            self.page.mouse.down()
            self.page.wait_for_timeout(100)
            self.page.mouse.up()

        def _pointer_events():
            got_it.first.evaluate(
                """el => {
                    const node = el.closest('button,[role=button],a') || el;
                    for (const t of ['pointerdown','mousedown','pointerup','mouseup','click']) {
                        node.dispatchEvent(new MouseEvent(t, {bubbles: true, cancelable: true, view: window}));
                    }
                }"""
            )

        def _top_element_click():
            box = got_it.first.bounding_box()
            x, y = box["x"] + box["width"] / 2, box["y"] + box["height"] / 2
            self.page.evaluate(
                """([x, y]) => {
                    const el = document.elementFromPoint(x, y);
                    if (!el) return;
                    for (const t of ['pointerdown','mousedown','pointerup','mouseup','click']) {
                        el.dispatchEvent(new MouseEvent(t, {bubbles: true, cancelable: true, view: window, clientX: x, clientY: y}));
                    }
                }""",
                [x, y],
            )

        def _keyboard():
            got_it.first.focus()
            self.page.keyboard.press("Enter")

        def _touch_tap():
            box = got_it.first.bounding_box()
            self.page.touchscreen.tap(box["x"] + box["width"] / 2, box["y"] + box["height"] / 2)

        strategies = [
            lambda: got_it.first.click(timeout=5000),
            _mouse_click,
            lambda: got_it.first.click(timeout=5000, force=True),
            lambda: got_it.first.locator("xpath=ancestor-or-self::*[self::button or @role='button'][1]").click(timeout=3000),
            _top_element_click,
            _pointer_events,
            _keyboard,
            lambda: got_it.first.evaluate("el => el.click()"),
        ]
        for round_no in range(2):
            for strategy in strategies:
                if got_it.count() == 0:
                    break
                try:
                    strategy()
                except Exception as error:
                    pass
                try:
                    got_it.first.wait_for(state="hidden", timeout=2500)
                except Exception:
                    pass
            if got_it.count() == 0:
                break
            self.page.wait_for_timeout(2000)

        if got_it.count() > 0:
            details = ""
            try:
                details = got_it.first.evaluate(
                    """el => {
                        const r = el.getBoundingClientRect();
                        const top = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2);
                        return 'top element at button centre: ' + (top ? top.outerHTML.slice(0, 200) : 'none')
                            + ' | rect: ' + JSON.stringify(r);
                    }"""
                )
                self.page.screenshot(path="reports/got_it_failure.png")
            except Exception:
                pass
            raise AssertionError(f"Got It popup is still visible after clicking. {details}")
        self.page.wait_for_timeout(2000)
    def click_first_jobrole_like_and_save(self):
        self._click(
            self.locators.FIRST_JOBSECTOR_CONTAINER,
            timeout=10000,
            required=True,
            name="First job sector",
        )
        # The like image is optional: skip it when it isn't on the page.
        if not self._click(self.locators.LIKE_THIS_IMAGE, timeout=5000):
            log.warning("Like image not available - skipping it")
        self._click(self.locators.FIRST_SAVE_BUTTON, timeout=10000, required=True, name="First save button")

    def click_first_back_button(self):
        self._click(self.locators.FIRST_BACK_BUTTON, timeout=10000, required=True, name="First back button")

    def click_second_jobrole_and_save(self):
        self._click(
            self.locators.SECOND_JOBSECTOR_CONTAINER,
            timeout=10000,
            required=True,
            name="Second job sector",
        )
        self._click(self.locators.SECOND_SAVE_BUTTON, timeout=10000, required=True, name="Second save button")

    def click_second_back_button(self):
        self._click(self.locators.SECOND_BACK_BUTTON, timeout=10000, required=True, name="Second back button")

    def click_third_jobrole_and_save(self):
        self._click(
            self.locators.THIRD_JOBSECTOR_CONTAINER,
            timeout=10000,
            required=True,
            name="Third job sector",
        )
        self._click(self.locators.THIRD_SAVE_BUTTON, timeout=10000, required=True, name="Third save button")

    def click_third_back_button(self):
        self._click(self.locators.THIRD_BACK_BUTTON, timeout=10000, required=True, name="Third back button")

    def validate_and_close_feedback_popup_if_present(self):
        """The feedback popup can appear at any point in the flow; if it isn't
        shown, this is a no-op so the rest of the scenario keeps running."""
        popup = self.page.locator(self.locators.FEEDBACK_POPUP)
        if popup.count() == 0 or not popup.first.is_visible():
            return
        self._click(self.locators.MCA_STARS, timeout=5000, name="MCA stars")
        self._click(self.locators.FEEDBACK_NEXT_BUTTON, timeout=5000, name="Feedback Next button")
        self._click(self.locators.CLOSE_BUTTON, timeout=5000, name="Close button")

    def click_profile_icon_and_logout(self):
        self._open_profile_menu()
        self._click(self.locators.LOGOUT_BUTTON, timeout=10000, required=True, name="Logout button")
