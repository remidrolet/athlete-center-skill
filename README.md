# Athlete Center skill

An independent browser-based skill for reviewing and updating whereabouts in [WADA Athlete Center](https://actr.wada-ama.org/). An agent reads the signed-in calendar, compares it with the athlete’s plans, applies authorized edits and checks the saved entries. The Python helper runs locally and only compares data.

> [!WARNING]
> **Privacy risk.** Using this skill can expose your personal information to your AI agent provider. Even a read-only check can send calendar text, screenshots or tool results containing your home address, travel plans, testing windows, phone number and building access instructions. These details can reveal where and when to find you.
>
> The Python planner runs locally, but the agent may send its inputs and outputs to the provider. Before granting browser access, review the provider’s data use and retention settings. Share only what the task requires, sign in yourself and verify saved changes in Athlete Center.

**New here?** This skill was tested in the **ChatGPT desktop app on macOS**. If your AI agent can open GitHub links and use a browser, copy the message below into its chat. The agent can retrieve the files for you. Sign in to Athlete Center yourself when the browser opens.

```text
Open https://github.com/remidrolet/athlete-center-skill and read the README and athlete-center/SKILL.md. Retrieve the full athlete-center folder and set up the skill for me. Open Athlete Center so I can sign in, then check next week’s calendar for missing or duplicate entries. Show me what you find and wait for my approval before making changes.
```

**Prefer to download it yourself?** Click **Code → Download ZIP** on GitHub. On a Mac, double-click the ZIP to unpack it. Give your agent access to the unpacked folder and ask it to use that copy for the steps above.

## Start here

1. Clone this repository or extract its ZIP. For Codex, place the `athlete-center` folder under `~/.codex/skills/` so that `~/.codex/skills/athlete-center/SKILL.md` exists. Check for an existing copy before replacing anything. Open a new chat and try `$athlete-center`. If unavailable, give the agent the repository and ask it to read [SKILL.md](athlete-center/SKILL.md) and this guide directly.
2. The agent needs interactive browser control with access to the athlete's signed-in tab. Let the athlete handle login and MFA. Use an authorized session and the user's current instructions. A previous chat's approval applies only to the action it covered. Keep passwords, session data, phone numbers, access codes and personal schedules out of reusable files.
3. Use Python 3.9+ with IANA time zone data for [plan.py](athlete-center/scripts/plan.py). If the system lacks time zone data, install the Python package `tzdata` in the agent's environment. [openai.yaml](athlete-center/agents/openai.yaml) supplies Codex display and invocation metadata. Other agents can read the Markdown and run the script directly.

### First message for the receiving agent

> Read README.md and athlete-center/SKILL.md. Use Athlete Center in my signed-in browser. Start with a read-only check of [dates]. Compare the daily training entry, overnight address and 60-minute slot against [my plan]. Show mismatches, proposed changes and the dates each recurring edit would affect. Wait for my approval before saving this batch. Verify every affected date afterward and report the quarter status. Leave quarterly submission to me.

Replace the bracketed text with the relevant dates and plans. Always read the current calendar before acting.

## Test the planner offline

Run from the extracted `athlete-center/` folder in a shell. This example uses fictional aliases.

```sh
python3 scripts/plan.py <<'JSON'
{
  "current": [
    {"start":"2027-02-01","kind":"training","value":{"rest":true}},
    {"start":"2027-02-02","kind":"training","value":null},
    {"start":"2027-02-03","kind":"training","value":{"place":"Venue A"}}
  ],
  "planned": [
    {"start":"2027-02-01","end":"2027-02-04","kind":"training","value":{"place":"Venue A"}}
  ]
}
JSON
```

Expect **edit**, **add**, **skip**, **inspect** in date order. Null means verified empty. An omitted observation needs inspection. Compare only confirmed, equivalent fields with stable aliases. The planner considers requested dates only and cannot identify unrelated series changes. It rejects multiple entries of one kind on a date. Resolve those in the calendar and check the full affected series before and after each write.

## Browser procedures verified in the English interface

### Compare and correct testing slots

- Open Calendar, select the current view button, then Week view. Read each dated row and open cards for truncated details. Verify the displayed zone and the event's local zone. Group contiguous dates only when the intended address, time, instructions and existing recurrence agree.
- With authorization to match overnight locations, preserve each local slot time. Open the slot, inspect its recurrence, choose Edit, then select the appropriate scope in **Edit this entry?**. Target the Edit button inside that dialog. Choose the exact saved address by tag and street. Check the phone field, calling instructions, AM/PM and both date boundaries. The site once prefilled the preceding day. Correct the actual field before saving.
- If a label differs at the same street, confirm the intended venue. For an approved rename, use Address book in desktop layout, the row's Edit pencil, Address tag, Next step and Save address. The star toggles Favorites. Verify the saved label and preserve the access notes.

### Update primary training locations

- Open an existing training or No training card first. Record its first and last dates, exceptions and reason. The No training editor observed here offered dates and reason only. Adding a venue alongside it created duplicate entries even after the site reported success.
- Use Add entry → Primary Training Location. Choose the saved address or New location. Enter the tag, country, town and street. Use Enter or the magnifier to search, then select the result. If offered, use **Keep what you typed** only for confirmed details. Check postal code and Extra instructions. Use the same start and finish only when appropriate. Supply the athlete's confirmed phone and contact method, including instructions to locate them. Leave optional hours blank if none were provided and the form permits it.
- Verify the inclusive dates, recurrence and zone. Save once. Check the result in Week view immediately. If the old No training entry overlaps, reconcile it before proceeding to another batch. Verify every date that would lose the old status has its intended replacement. Include the full scope in the authorization.
- **One travel day remaining.** Open the original No Training card → Edit → All entries → Edit → Does not repeat, then set the travel date and reason and choose Update. Use this only if the whole original series is in scope and exactly one no-training date should remain. Other patterns need their own date-by-date reconciliation.

### Verify and recover

Wait for the expected dialog or dated rows. A calendar briefly showing zero events can still be loading. If a save times out, reread the calendar before retrying. Check each affected day and adjacent dates for the intended venue or reason, no duplicate warnings, accurate slot and overnight details, and correct local times. Open saved entries to verify phone and instructions. Check Quarters for the displayed submission and compliance status. Report unresolved dates explicitly. Updating entries and submitting a quarter are separate actions.

The live workflow covered calendar review, slot corrections, address-tag editing, training additions and a no-training recurrence correction. Travel and competition forms and quarterly submission were not tested end to end. No outgoing requests were captured.

## License

[MIT License](LICENSE)
