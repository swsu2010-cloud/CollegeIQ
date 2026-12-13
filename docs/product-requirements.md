# CollegeIQ MVP requirements

Confirmed MVP scope · December 13, 2026

## Release outcome

A student can start in grade 9, 10 or 11, choose a useful action, return to record what happened and use that history to explain a college or major choice. A student who changes direction can see which earlier conclusions need another look.

## Confirmed scope decisions

These decisions supersede earlier scope proposals in the planning documents.

| Decision | Included | Excluded |
| --- | --- | --- |
| Access | Student-only accounts with a printable summary the student chooses to share | Parent and counselor logins |
| Transcript | Manual entry plus PDF upload and extraction with student review | Automatic import without approval |
| Discovery | Nationwide US undergraduate college search, personalized recommendations and student-selected favorites | Guaranteed completeness of every program detail |
| AI counseling | Personalized suggestions and follow-up chat about a suggested action, saved record or college comparison. Explain what evidence informed the answer. | Unrestricted general-purpose chat |

## Must have

| ID | Student capability | Acceptance criteria |
| --- | --- | --- |
| M1 | Start with a partial profile | Enter grade and an interest or choose undecided. Add time, budget and location constraints when relevant. Get an exploration suggestion without a transcript, award, college list or intended major. Return to the saved profile in another session. |
| M2 | Record academic history | Enter courses manually or extract them from a PDF by year and term, including subject, level, grade, grading scale and planned, in-progress or completed status. Show extracted courses as a draft. Flag uncertain values and likely duplicates. Allow corrections, omissions, backfill and cancellation. Only confirmed entries can update the profile or inform guidance. If extraction fails, offer manual entry. Missing information stays unknown. |
| M3 | Build a multi-year portfolio | Add, edit and remove activities, sports, awards, achievements, projects, volunteering, jobs and family responsibilities. Record dates, role, effort, outcome, reflection and an optional supporting reference. Update a continuing activity without duplicating it or losing earlier milestones. |
| M4 | Get personalized AI guidance | Offer one to three feasible actions with a reason tied to a stated interest, goal or constraint. Explain expected effort, cost and what the student might learn. Include a free option. Ask for clarification when information is insufficient. Support follow-up questions about the selected action, record or comparison. Explain the evidence used and adapt to clarified constraints. Keep AI drafts separate from student statements until reviewed. |
| M5 | Maintain a semester roadmap | Accept, edit, defer, dismiss or complete an action. At a check-in, show changes since the last term, revisit unfinished goals and save a reflection. Preserve prior interests and decisions when goals change. |
| M6 | Build and compare a shortlist | Search US colleges nationwide by name, state or major. Draw recommendations from the nationwide catalog and explain each using a student priority and a cited college fact. Save favorites and compare two college or program options side by side. Show academic offerings, major entry rules, learning environment, location and cost preferences. Label each criterion as supported, a concern or unknown. Include both an undecided path and a program requiring a major choice. |
| M7 | Explain fit with evidence | For each favorite, let the student write or revise a reason for choosing the college and, when relevant, the major. Link it to a dated student record and an official program source. Show a tradeoff and an unresolved question when applicable. Label incomplete reasons as drafts. |
| M8 | Identify readiness gaps | Separate published requirements from optional guidance. Compare recorded coursework with each applicable requirement. Distinguish completed, underway, planned, unmet and unknown. Suggest a next action for a gap. Never infer a missing course from an incomplete transcript. |
| M9 | Reconsider a choice | When a related record, preference or reviewed school fact changes or is removed, flag affected conclusions and explain why. Allow revision or removal. Leave unrelated reasons intact. |
| M10 | Take away a usable summary | Preview, edit and print a summary with selected experiences, college and major reasons, source links, gaps, questions and next actions. Only the student controls printing and sharing. Exclude private reflections unless the student selects them. |

## Requirements that apply throughout

- **Evidence.** Show the official page, applicable year, date checked and a short summary of each school claim. Label student-reported information. Missing, outdated or conflicting sources produce a question for verification. A published course listing alone does not establish eligibility.
- **Student control.** Recommendations never silently change a record, goal or shortlist. No fabricated accomplishments, admissions guarantees or probability scores.
- **Privacy.** Profiles are private by default. Students can correct, export and delete their records. One student cannot access another student's profile. Exclude student IDs and dates of birth from imported records. Discard the source PDF after review, cancellation or failure. Use fictional records in examples.

## Release checks

| Scenario | Passing result |
| --- | --- |
| Aarav, freshman, enjoys soccer, math and robotics | With no awards, transcript or college list, Aarav chooses a free activity that fits his schedule and finds it saved when he returns. |
| Sophia, sophomore, exploring biology and medicine | Sophia records a volunteering milestone, revises her interest and gets a different suggested action. Her earlier reflection and completed goal remain visible. |
| Ethan, junior, exploring computer science | Ethan enters earlier coursework, compares two programs and prints a reason grounded in his project and an official program source. He can identify a requirement, an optional suggestion and an unresolved question. |
| Transcript review | Ethan corrects a misread grade, skips a duplicate and confirms the import. Only his approved courses affect readiness. Canceling another import leaves his profile unchanged. An unreadable PDF still allows manual entry. |
| Nationwide discovery | Verify search coverage across all 50 states and DC. With matching preferences in different regions, verify that recommendations can draw from each region. Missing program details stay unknown. |
| Focused follow-up | Aarav asks why an activity was suggested, then says he has only one hour a week. The reply explains the original reason and offers a feasible alternative without changing his saved goal. |
| Student-controlled sharing | Sophia previews and prints selected information. Her unselected reflection and original transcript PDF stay out of the report. The recipient gains no account access. |
| Evidence changes | When Ethan deletes the project, the linked reason requires review and the deleted material disappears from the summary. Other reasons stay intact. |
| Incomplete information | A missing grade and an outdated program page lead to verification questions. Neither becomes a confirmed gap or a satisfied requirement. |

## Should have if capacity permits

- Filter the portfolio by year or activity type.
- Compare a third program in the same view.
- Offer optional reminders for a semester check-in.

## Outside the MVP

Admission probability modeling, essay drafting, application submission and deadline management, financial aid calculators, school information system integrations and automated monitoring of college websites.
