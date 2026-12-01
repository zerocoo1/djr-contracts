# Context: DevJobRadar

The full glossary is in `djr-platform/CONTEXT.md`. Terms used most in this repo:

- **JobPosting**: one vacancy from one source, with the original text, source URL and retrieval time.
- **PostingSnapshot**: the posting's text and status as seen at one retrieval time.
- **Requirement**: one extracted requirement (skill, seniority, location, contract), with the supporting quote.
- **MatchReport**: result of checking one posting against the profile: eligibility, fit score, reasons, gaps, unknowns.
- **Eligibility**: `matches`, `needs_clarification` or `conflicts`. Decided by rules, not by the model.
