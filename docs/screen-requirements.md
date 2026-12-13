# CollegeIQ screen requirements and user flows

Step 5B · Proposed for review · Based on the [confirmed MVP](product-requirements.md) and [Aarav’s journey](user-journey-aarav.md)

## How Aarav moves through CollegeIQ

The screen numbers are references. Aarav can explore colleges on his first visit or spend a semester on one project without choosing a school. His grade changes the suggestions he sees, never the tools he can access.

| Moment | Route | What Aarav leaves with |
| --- | --- | --- |
| Freshman, first visit | 1 Welcome → 2 Onboarding → 3 Dashboard → 6 AI Counselor → 9 Roadmap | A free, one-hour experiment to distinguish a soccer ball from a cone. He can also accept the Dashboard suggestion directly. |
| Freshman, after practice | 3 Dashboard → 9 Roadmap → 5 Activities → 6 AI Counselor → 9 Roadmap | A result table, a private hypothesis about the gym floor and a second test he can defer during soccer season. |
| Sophomore, transcript update | 3 Dashboard → 4 Academic Profile → 9 Roadmap | Reviewed courses and a revised plan based on the corrected Geometry grade. |
| Sophomore, spring check-in | 9 Roadmap → 5 Activities → 2 Update interests → 3 Dashboard | A lighting experiment added to the same project and new guidance about evaluating models. His robotics history remains. |
| Junior, discovery | 3 Dashboard → 7 Explorer → 8 Fit & Comparison → 6 AI Counselor → 8 Fit & Comparison | Two saved options, a reason for each and a question about lab eligibility. |
| Junior, eligibility changes | 3 Dashboard → 8 Fit & Comparison → 9 Roadmap | A corrected comparison and an action to investigate another undergraduate opportunity. |
| Junior, counselor meeting | 8 Fit & Comparison → 4 Academic Profile → 8 Fit & Comparison → 10 Readiness Report | A printable summary showing planned senior math, selected project evidence and questions for his counselor. |

## Rules for every screen

- **Returning to a task.** Dashboard is home after sign-in. Opening a linked record or asking a follow-up preserves the original task, selected schools and unsaved text during that visit. Returning shows any confirmed changes. Before discarding edits, offer to keep editing or discard them.
- **Student control.** Suggestions and extracted records stay separate from saved facts until accepted. Clearly identify student reports, AI drafts and published information. Never infer an achievement, declare a missing course from incomplete data or estimate admission odds.
- **School evidence.** Each school claim links to an official source with a short summary, applicable year and date checked. Missing, stale or conflicting evidence creates an open question. College A and College B below are fictional examples.
- **Privacy.** Only Aarav can access his account. From any signed-in screen he can reach account controls to export his data, request deletion with confirmation or sign out. Private reflections are excluded from reports by default.
- **Recovery.** If a save fails, retain the edits for retry during the visit and identify what remains unsaved. If AI guidance is unavailable, manual entry, goal editing, search and saved records remain usable.

## Screen requirements

### 1. Welcome & Sign In

- **Purpose** — Give Aarav private access to a plan he can revisit.
- **Information** — Explain what a student can do, what stays private and that starting requires no transcript or shortlist.
- **Actions** — Create a student account, sign in or recover access.
- **AI role** — None. No personal profile or recommendations appear before sign-in.
- **Navigation** — New students enter 2. Returning students go to 3 or resume incomplete onboarding in 2. Failed sign-in offers retry or recovery.
- **Success** — Aarav returns after practice and finds his own saved goal without repeating onboarding.

### 2. Student Onboarding & Profile Updates

- **Purpose** — Establish enough context for a useful first suggestion and let Aarav revise it later.
- **Information** — Grade, interests or undecided, optional experience, available time, budget, location preferences and possible majors. Show saved answers on return.
- **Actions** — Enter ninth grade, soccer, math, AI, one hour a week and a preference for free options. Skip college and transcript questions. Later update interests without deleting prior reflections.
- **AI role** — Ask a short clarifying question when useful. Offer exploration ideas to undecided students without assigning a major.
- **Navigation** — Continue to 3. When opened from a term check-in, return to 9 or view refreshed suggestions in 3.
- **Success** — Aarav reaches a feasible suggestion with no grades, awards or target schools. He can later add computer vision without losing his original interests.

### 3. Personalized Dashboard

- **Purpose** — Answer “What can I do today, and what changed since I was here?”
- **Information** — Current goal, recent progress, one to three suggestions, pending reviews and the next check-in. On a first visit, lead with an attainable action. When evidence changes, identify the affected reason.
- **Actions** — Accept, edit, defer or dismiss a suggestion, resume a goal, inspect an update or change profile answers.
- **AI role** — Explain why each suggestion fits, the time and cost involved and what Aarav could learn. Include a free option.
- **Navigation** — Reach 2 and 4–10 directly. Ask about a suggestion in 6 or save it to 9 without opening chat.
- **Success** — Aarav saves Friday’s one-hour classifier experiment once. The dashboard and roadmap show the same goal when he returns.

### 4. Academic Profile

- **Purpose** — Maintain an accurate course history for planning and readiness checks.
- **Information** — Courses by year and term, subject, level, grade, grading scale and planned, in-progress or completed status. Show PDF results separately with uncertain fields and possible duplicates identified.
- **Actions** — Enter or backfill courses manually, upload a PDF, correct fields, omit duplicates, confirm selected entries or cancel. Edit or delete saved records.
- **AI role** — Extract proposed course details. Keep unreadable fields unknown. Exclude student IDs and dates of birth. Discard the PDF after review, cancellation or failure.
- **Navigation** — Return to 3, inspect an affected requirement in 8 or revise a goal in 9. On extraction failure offer manual entry or retry.
- **Success** — Aarav skips a duplicate Algebra I entry and corrects Geometry. Only approved rows affect guidance. Canceling a second import leaves his history unchanged.

### 5. Activities & Achievements

- **Purpose** — Keep a dated account of what Aarav tried, learned and contributed across school years.
- **Information** — Activities, sports, projects, awards, volunteering, jobs and family responsibilities with dates, roles, effort, outcomes, milestones, private reflections and optional supporting references.
- **Actions** — Add, edit or remove entries. Link a goal to an existing project, add results and distinguish a hypothesis from a finding.
- **AI role** — Ask what else changed between the grass and gym photos. Offer an editable reflection prompt without claiming the background caused the error.
- **Navigation** — Return to the originating goal in 9, ask a question in 6 or inspect linked fit reasons in 8.
- **Success** — The freshman result table and sophomore lighting test appear under one project. Removing evidence flags only reasons that relied on it.

### 6. AI Counselor

- **Purpose** — Resolve a specific question about a suggestion, record, goal or college comparison.
- **Information** — Identify the selected topic, relevant profile details, supporting sources and unresolved questions. When opened without context, invite Aarav to choose a topic.
- **Actions** — Ask why an option appeared, clarify constraints, compare alternatives, accept a proposed change or leave without saving.
- **AI role** — Explain why a no-code experiment fits one hour. If Aarav has ten minutes, suggest drawing a results table. When evidence is insufficient, ask a focused question or identify what needs verification.
- **Navigation** — Return to the originating screen with its context, or send an accepted action to 9. An approved fit draft returns to 8 for review.
- **Success** — Aarav can shorten today's task while keeping his spring experiment. Asking a question alone never changes his plan.

### 7. College Explorer

- **Purpose** — Discover US undergraduate options and revisit favorites.
- **Information** — Nationwide results across all 50 states and DC, active filters, saved choices, recommended programs and reasons for each recommendation.
- **Actions** — Search by name, state or major, refine or clear filters, save or remove favorites, inspect one option or select two to compare.
- **AI role** — Explain why a computer science program surfaced for an AI interest using Aarav’s image project and a cited undergraduate offering. Mark uncertain access explicitly.
- **Navigation** — Open 8 with one or two choices. Return with search criteria intact. If no results match, offer to relax a filter without changing it automatically.
- **Success** — Aarav saves a direct-entry program and an undecided option, then reopens both without repeating the search.

### 8. College Fit & Comparison

- **Purpose** — Decide why a college or major belongs on the shortlist and what remains uncertain.
- **Information** — For one or two options, show offerings, major entry rules, environment, location and cost priorities. Mark each criterion supported, a concern or unknown. Separate published requirements from optional advice. Track coursework as completed, underway, planned, unmet or unknown.
- **Actions** — Inspect sources, link a dated experience to a program fact, write or revise a fit reason, record a tradeoff or question, change priorities and resolve flagged reasons. Incomplete reasons remain drafts.
- **AI role** — Explain how the vision project course connects to Aarav’s experiments. When a reviewed source restricts College B’s lab to graduate students, flag the affected claim and explain the change. Preserve the separate reason about exploring majors.
- **Navigation** — Return to 7, inspect evidence in 4 or 5, ask in 6, add a gap to 9 or preview 10.
- **Success** — Aarav keeps both colleges, revises the lab claim and sees that planned senior math remains an open requirement. Optional summer coding stays separate.

### 9. My Roadmap

- **Purpose** — Turn guidance into a manageable semester plan and revisit decisions over time.
- **Information** — Current and deferred goals, timing, effort, linked requirements, completed work and changes since the previous term.
- **Actions** — Create, accept, edit, defer, dismiss or complete a goal. During check-in, revisit unfinished work, save a reflection, update interests and choose what carries forward.
- **AI role** — Suggest smaller steps during soccer season and explain how new interests affect proposed actions. Keep past decisions intact.
- **Navigation** — Update interests in 2, record coursework in 4, add results in 5, ask in 6 or inspect a linked requirement in 8. Return to 3 with the current goal.
- **Success** — Aarav completes the first test, defers the second until spring and later resumes it without recreating the project or losing the first result.

### 10. Readiness Report

- **Purpose** — Prepare a student-controlled summary for a conversation with a counselor.
- **Information** — Preview selected experiences, college and major reasons, official links, gaps, questions and next actions. Identify unresolved claims before printing.
- **Actions** — Select or omit items, edit summary wording, preview and print. Choose explicitly whether to include a private reflection. Cancel without sharing.
- **AI role** — Offer a draft from selected evidence only. Keep unsupported claims out of confirmed reasons and present open items as questions.
- **Navigation** — Correct evidence in 4 or 5, revise reasons in 8 or update next actions in 9. Return to the preview with selections preserved and affected text refreshed.
- **Success** — Aarav prints his project results and two questions about senior math and undergraduate lab access. The source PDF, unselected reflections and deleted evidence are absent. The recipient gets no account access.

## MVP coverage

| Confirmed requirement | Primary screen | Where Aarav uses the result |
| --- | --- | --- |
| M1 Partial profile and return | 2 | 1, 3 |
| M2 Academic history | 4 | 8, 9 |
| M3 Multi-year portfolio | 5 | 8, 10 |
| M4 Personalized guidance | 6 | 3, 9 |
| M5 Semester roadmap | 9 | 3, 5 |
| M6 Nationwide discovery and comparison | 7, 8 | 10 |
| M7 Evidence for fit | 8 | 10 |
| M8 Readiness gaps | 8 | 9, 10 |
| M9 Changed evidence and priorities | 8 | 3, 10 |
| M10 Printable summary | 10 | Student-selected printout |
