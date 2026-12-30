---
name: athlete-center
description: Use for WADA Athlete Center whereabouts requests. Convert plain-language plans into calendar changes, review date ranges and recurring entries, and apply and verify authorized updates in the athlete's signed-in browser.
---

Before first accessing a signed-in calendar, warn the athlete that the agent provider may receive personal whereabouts, contact details and access instructions through browser text, screenshots and tool results, even during read-only checks. Limit observations to the requested dates and fields. Use aliases in planner input and avoid exposing private details in tool output.

Use the computer-use browser tool with https://actr.wada-ama.org/ and reuse a signed-in tab. Hand sign-in to the athlete if needed. Keep credentials, access instructions and personal contact details out of files and reports.

## Prepare a batch

Interpret the athlete's request yourself. Accept conversational updates and itineraries. Identify the local dates, year, time zones, address book labels and exceptions. Distinguish the last night from checkout day. Keep overnight, 60-minute slot, training, competition and travel independent. Clarify missing or conflicting details together. Never infer rest days from gaps or move the slot just because a hotel changed.

Inspect Calendar in Month view. Select the button whose accessible name ends in the full weekday, month, day and year. Verify the selected date in Day view and check the displayed Timezone. Read the event rows and open relevant cards for full details. Use back to dismiss Calendar Event Details. A count or Compliant label alone cannot establish the correct address or time. Use Quarters to cross-check filing status when relevant.

Run python3 scripts/plan.py relative to this skill with JSON on stdin. Build the input yourself using temporary aliases for matching addresses. Example for two nights with one already correct and the other verified empty

    {"current":[{"start":"2027-02-01","kind":"overnight","value":{"place":"Hotel A"}},{"start":"2027-02-02","kind":"overnight","value":null}],"planned":[{"start":"2027-02-01","end":"2027-02-02","kind":"overnight","value":{"place":"Hotel A"}}]}

Dates are inclusive. Use slot values like {"place":"Hotel A","time":"07:00","zone":"Europe/Rome"}, training with place or {"rest":true}, and travel or competition with complete local timing and itinerary details. Compare equivalent fields including any relevant exceptions. Omit unobserved dates from current. Resolve inspect rows before applying. For multiple same-category events on one date, match each by its full details individually in the browser. The script compares one per category per date.

Preview grouped changes, exceptions and scope for approval when needed. A planning request alone authorizes a preview. Apply only authorized changes. Keep quarterly submission separate and require explicit submission instructions.

## Apply through the website

For every new or edited entry, supply a reachable phone number and clear instructions for contacting and locating the athlete, even when marked optional. Check the entry phone field and the linked address's Extra instructions and security measures. Preserve valid existing details, using only the athlete's confirmed number, preferred calling method and instructions specific to that location. If missing, ask for the necessary details together before saving. If the event has no dedicated fields, verify the linked address carries them or flag the limitation. Check them again in saved details. Never copy another hotel's access details.

Use Week view to compare dated rows across a quarter. Check the actual Repeat from and Repeat until dates on step 2, even after selecting This and future entries. The site can prefill a day earlier than the clicked date. Recheck the local time, AM/PM and dates after corrections. Verify adjacent days and each affected row after saving.

- For add, use the selected date's Add event or Add entry, then Travel, Competition/Event, Primary Training Location, Overnight address or 60-Minute time slot. In New overnight address choose Address book, combobox Address, verify the precise match, then Next step. Use New location only with complete details. Read the current wizard for subsequent fields and validate all dates, times and repeat settings before saving.
- For edit, open the entry in Day view, verify Calendar Event Details and click Edit. Recurring entries may stack a second dialog called Edit this entry? Scope the next Edit button to that dialog. Choose This entry for individual exceptions. Use This and future entries or All entries only when every affected occurrence is known and authorized. Check series boundaries and adjacent days. Preserve unrelated details and any linked entries. Stop on unexpected replacement prompts.
- Allow up to 60 seconds per transition. Wait for the intended heading and controls. An old panel can disappear and the prior page reappear for several seconds before the wizard loads. Refresh observations after each action. If the session expires, reconcile from Calendar after login.
- Save once and read the result. Reopen each affected day from Calendar and compare persisted values against the plan with the script. On timeout or interruption, reconcile before continuing. Never retry an uncertain write blindly. Report verified dates, skipped matches and unresolved items separately. For an authorized quarterly submission check the site's final status independently.
