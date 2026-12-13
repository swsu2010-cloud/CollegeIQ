# CollegeIQ product plan

Draft 1 for discussion | December 13, 2026 | No implementation decisions approved

## What students should be able to do

By the end of junior year, a student should be able to explain what matters to them, what they have tried, how their interests have changed, and why each college on their shortlist deserves a place there. If a program requires a major choice, the student should be able to explain that choice with examples from their own experience.

The first design test is whether a ninth grader with no awards and no target schools can still get a useful next step. The second is whether that same student, two years later, can trace a college recommendation back to their experiences and the college's own published information.

## MVP scope

Start with a student working independently in grades 9–11, exploring US undergraduate programs. Allow entry in any grade and backfill earlier years. The [confirmed MVP requirements](product-requirements.md) define student-only access, transcript review, nationwide US discovery and focused AI guidance. Use fictional records for design, testing and the public demo.

### One student over three years

| When | What the student does | What CollegeIQ gives back |
| --- | --- | --- |
| Grade 9, explore | Maya likes maps, helps at her family's shop and plays soccer. She has no major in mind. | A choice of small experiments that fit her schedule. She decides to map which teammates have trouble getting to practice. |
| Grade 10, investigate | Maya adds algebra, a map project, feedback from her coach and a reflection about enjoying interviews more than coding. | A timeline of what changed and a way to compare urban planning and data science. She chooses to interview a transit planner. |
| Grade 11, evaluate | Maya adds her course history, commuting limits and top schools. One program offers a community mapping studio. | A comparison of programs, evidence for each fit claim, unresolved questions and a senior course planning checklist to discuss with her counselor. |

The student can drop an old goal without erasing the experience. A late starter can record just the few past experiences they consider meaningful.

## The repeated student experience

1. **Get started.** Ask for grade, interests, available time and one experience. Let students skip questions and say they are undecided. Show a useful suggestion before asking for a full transcript.
2. **Build a timeline.** Record courses by term, level, grades and grading scale. Capture activities, sports, work, family responsibilities, awards, projects and achievements. Each entry can include dates, role, effort, outcome, a reflection and an optional supporting reference. Let an ongoing activity span multiple years.
3. **Choose a next step.** Offer up to three options tied to the student's stated goals and constraints. Explain the reason, time or cost, and what the student could learn. Include a free, accessible option. Let the student edit, defer or dismiss suggestions.
4. **Check in each term.** Show what changed, invite a short reflection and revisit unfinished goals. Preserve previous interests and the student's reasoning so a change in direction makes sense later.
5. **Compare colleges and majors.** Let students add favorites at any time. Compare academic offerings, major entry rules, learning environment, location, cost priorities and personal preferences. Mark each as supported, a concern or unknown. Show how the student's priorities affect the comparison.
6. **Review readiness.** For each favorite, separate published requirements from optional exploration. Show completed, planned and missing coursework, open questions, and the evidence behind the student's reasons. Produce an editable summary the student can take to a counselor.

## What counts as evidence

A student record shows what the student has done. A school source shows what an institution offers or requires. The student decides whether the connection is meaningful. Keep those three pieces visible and editable.

### Example fit note for a fictional college

> I enjoyed interviewing teammates about transportation and turning their answers into a map. I want to try the community mapping studio at Lakeview because I could use both skills on a neighborhood project.

| Part | What the student can inspect |
| --- | --- |
| Student evidence | Grade 10 map project and reflection. The coach's feedback is student-reported. |
| College evidence | Fictional studio description for this example. A real record needs an official page, relevant year, source excerpt or summary, and date checked. |
| Open question | Can first-year students outside the major enroll? Keep access marked unknown until verified. |
| Next step | Check the course catalog or ask the department before treating studio access as a reason to enroll. |

If a source is missing, outdated or contradictory, show the uncertainty and a way to resolve it. If the student removes a supporting record, flag affected notes for review. Never invent achievements, imply a student must win awards, or convert fit into admission odds. Keep suggestions distinct from the student's own words.

## First version and later expansion

| First version | Defer until the core experience works |
| --- | --- |
| Manual entry and PDF extraction with student review | School-managed transcript imports |
| Multi-year timeline and term check-ins | School integrations and automatic reminders |
| Personalized AI suggestions, focused follow-up chat and student-selected goals | Parent and counselor accounts with sharing controls |
| Nationwide US college search, recommendations and favorites | Automated source refresh |
| Side-by-side fit notes and printable counselor summary | Senior application management and essay tools |

Include programs requiring a major choice and options for undecided students. Ground AI suggestions in student records and cited school information. Students review drafts before saving.

## Student privacy and trust

Keep profiles private by default. Collect only what supports a student task. Avoid student IDs, exact birth dates and unnecessary transcript details. Provide correction, export and deletion. Keep student records, credentials and private files out of GitHub, screenshots, prompts used in public documentation and demo recordings. Before a real-student pilot, review age and consent requirements, access controls, retention, deletion and any third-party processing for the intended setting.

## How we will refine and build

| Stage | Deliverable | Decision before advancing |
| --- | --- | --- |
| 1. Agree on scope | This plan, revised after discussion | Who uses it, which schools, how transcripts enter and what the demo must show |
| 2. Walk through the experience | Sketches of home, timeline, term review, college comparison and fit detail using Maya's story | Can a student explain the next step and find the evidence? |
| 3. Plan implementation | Data model, source review process, privacy design, technology choices and test plan | Approve the build scope and decide where AI adds value |
| 4. Build after approval | First the profile and timeline, then check-ins, then comparisons and the summary | Verify each step with fictional records before expanding |
| 5. Evaluate and document | Usability findings, corrected issues, demo video and two-page Maven submission | Verify claims, links, screenshots and access permissions |

### Proposed acceptance tests

- A freshman with no transcript, awards or shortlist can save an interest and choose a feasible next step.
- A sophomore returning after a term can update a sport, change interests and still see the earlier record.
- A junior starting from scratch can enter prior coursework, compare two programs and distinguish a requirement from a suggestion.
- A student can trace every published requirement to an official source and every personal claim to a record they control. Missing evidence produces a question.
- Changing a grade, deleting an activity or revising a priority updates or flags the relevant conclusions.
- A student can explain one reason for fit, one tradeoff and one remaining question using the counselor summary.

See [Maven submission plan](maven-submission.md) for the evidence to collect during the project.
