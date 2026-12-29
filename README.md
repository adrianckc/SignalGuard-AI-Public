# SignalGuard AI v1.10 · Offline SOC investigation demo

**[Download demo.html](https://github.com/adrianckc/SignalGuard-AI-Public/releases/download/v1.10-demo/demo.html)** · [香港繁體中文](README.zh-HK.md) · [SOC Investigation Portfolio](https://github.com/adrianckc/SOC-Investigation-Portfolio)

**A web gateway says it blocked a request. A proxy later reports that it allowed the same request. Would you still trust an AI suggestion that the case is harmless?**

I built this bilingual exercise so analysts can challenge a suggestion, cite the strongest available record and explain what still needs checking. The public demo uses **scripted suggestions and synthetic records**. The full application, including optional local AI, remains private.

![SignalGuard AI v1.10 showing a gateway block and a late proxy record alongside the analyst's review. Offline demonstration by Adrian Choy.](preview.png)

## Try a case in two minutes

1. Save [demo.html](https://github.com/adrianckc/SignalGuard-AI-Public/releases/download/v1.10-demo/demo.html) and open the downloaded file in a desktop browser with JavaScript enabled. You can disconnect first. If your browser previews the file as text, [download the ZIP](https://github.com/adrianckc/SignalGuard-AI-Public/archive/refs/tags/v1.10-demo.zip), extract it and open `demo.html`. No installation, account or API key is required.
2. Start with **Portal request** at **09:05 UTC**. Check whether W1 and W2 describe independent decisions. Choose **Unaided**, **Evidence guide** or **AI example**. In the last view, **Check this claim** compares the scripted suggestion with the records.
3. Pick a finding, cite one record and select **Review my decision**. Compare your reasoning with the reference. Advance to **09:12** and decide what the late proxy record changes. You can switch the timeline between event time and arrival time.
4. **Save bilingual handover** writes an English and Traditional Chinese text file with your choice, the reference, its limits, the visible records and a suggested next step. Select **Account session** for the second case. Use **繁體中文** to change language without losing your selection.

| Synthetic case | Question for the reviewer |
| --- | --- |
| WEB-07 · Portal request | Does a forwarded copy confirm a second block? What would show whether the application received the request? |
| ID-16 · Account session | Does a failed sign-in rule out use of an existing session? What if activity logs are missing? |

## What changed in v1.10

The timeline now shows the selected citation and provides a focus-preserving jump to analyst review. Changing the evidence snapshot clears stale choices; switching language preserves the current choice. No new model inference, real SIEM connector, review judgment or handover logic is introduced. The strict offline content security policy retains all non-hash directives; both hashes are verified against the exact inline script and style content. See [historical candidate evidence](UI_REVIEW_CANDIDATE.md).

## Scope and verification

- **IBM QRadar, Microsoft Sentinel, Splunk and Elastic** are offline views of the same fictional evidence. Expand the field guide to inspect the illustrative mappings. There are no production connectors or native log imports.
- The demo runs entirely in one HTML file. Reloading clears the review. Any handover you download stays on your device until you remove it. The demo cannot approve closure, block an address or change a system.
- The v1.10 local offline browser verification covers **120 combinations** of two languages, two cases, two snapshots, five views (mixed plus four individual platforms) and three review modes. Four bilingual handovers were each checked from both UI language settings (eight complete exports); compared with the v1.9 frozen baseline, only the two version-label headers change. The current verification checks four viewport widths (320, 390, 768 and 1440 px), keyboard focus, citation clearing and language-state preservation. These are functional checks; no model accuracy or time savings are claimed.

[Release and checksum](https://github.com/adrianckc/SignalGuard-AI-Public/releases/tag/v1.10-demo) · [Use and licensing](NOTICE.md) · [Adrian Choy](https://github.com/adrianckc)
