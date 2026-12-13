# CollegeIQ competitive analysis

December 13, 2026 · Step 1 · Product planning

## Recommendation

Give students a reason to return each semester before they have a college list. Let them record one experience, say what they learned and choose something to try next. By junior year, they should be able to use those same records to explain why a particular program belongs on their list and what could change their mind.

**The strongest opportunity to test is whether students can revise a college choice as their evidence changes.** Several products already explain matches, save achievements or provide long-term guidance. The public materials reviewed give less detail about how a change in a student's interests or a program's requirements affects a specific reason the student previously saved.

## Scope and method

This review compares seven public product descriptions and help centers against the [CollegeIQ product plan](product-plan.md). It assumes a US undergraduate planning context for grades 9–11. Links in each row point to the evidence for that row. The comparison describes documented capabilities. It does not establish how well the products work, whether a feature is available in every plan or whether an undocumented feature is absent. No signed-in accounts or student records were used.

**Identity caveat.** I used [CollegePilot at collegepilot.app](https://collegepilot.app/) and OpenAI's built-in College Planner. For Orbi, I provisionally used [OGcollege's India-focused AI counselor](https://ogcollege.io/). Its conversational approach is relevant, but its admissions process is a poor proxy for US requirements. Confirm the intended Orbi before using it as a direct competitor in the Maven submission.

## Feature comparison

| Platform and sources | Student information used or saved | How it helps a student choose | Planning and follow-through | What CollegeIQ should learn |
| --- | --- | --- | --- | --- |
| [CollegePilot](https://collegepilot.app/) | Academics, interests, goals and extracurricular activities | Explains college recommendations and reviews activity impact | Profile-aware AI counselor, readiness review and deadline check-ins | Make it easy to inspect the exact activity and program detail behind a suggestion. |
| [Orbi from OGcollege](https://ogcollege.io/) | Questions and exam context supplied by the student | Conversational advice using Indian admissions data, with access to student mentors through OGcollege | Text or voice guidance on exam preparation and college decisions | Let students start with one question and save a useful follow-up for a counselor. |
| [College Planner in ChatGPT](https://help.openai.com/en/articles/20001603-using-college-planner-in-chatgpt) | Saved intake answers, schools and tasks for US four-year college planning in grades 10–12 | Researches schools and links to sources for requirements and deadlines | Editable application checklists, financial aid tasks and timeline | Use source links and editable tasks for early exploration, including grade 9. |
| [CollegeVine admissions calculator](https://www.collegevine.com/admissions-calculator) | Academic profile, extracurriculars, background and intended major | Estimates admission chances and breaks down contributing factors | Offers suggestions for improving admission chances | Show how changing a preference affects the shortlist. Keep academic eligibility, personal fit and admission odds distinct. |
| Scoir [activity records](https://help.scoir.com/article/ozovi1gubi-recording-your-activities-and-achievements), [preferences](https://help.scoir.com/article/dhmeyh1e86-for-students-the-scoir-mobile-app-me) and [résumé](https://help.scoir.com/article/thrcjtnpj9-create-a-resume) | Sports, jobs, awards, clubs, volunteering and other experiences | A preference questionnaire informs college matches | Reuses profile entries in an exportable résumé | Record an experience once. Reuse it in a reflection, a comparison and a counselor summary. |
| Naviance [student overview](https://ps.powerschool-docs.com/naviance-student/latest/naviance-student-overview) and [college research tools](https://ps.powerschool-docs.com/naviance-student/latest/college-research-tools) | Assessments, course plans, achievements, journal entries and attachments | SuperMatch explains how a school fits selected criteria | School-based planning, portfolios and sharing with counselors | Connect the match explanation directly to a student's dated reflection and a specific program opportunity. |
| [Crimson Education](https://www.crimsoneducation.org/us/campaigns/ivy-league-admissions-consulting) | Individual goals, extracurriculars, honors and research | A strategist helps build a college list and an application narrative | Individual planning from grade 9, including projects and milestones | Revisit goals each term and give students room to abandon an early direction. |

## Where the comparisons change our plan

### 1. Starting early is useful, but already available

[Crimson](https://www.crimsoneducation.org/us/campaigns/ivy-league-admissions-consulting) describes guidance beginning in ninth grade. [Naviance](https://ps.powerschool-docs.com/naviance-student/latest/naviance-student-overview) supports achievement tracking across school years. A more specific opportunity is the freshman who has no résumé, chosen major or target school.

**Test** whether a student can start with a hobby, a household responsibility and a time constraint, then choose a free activity they could try this week. They should be able to skip a transcript upload.

### 2. A reason for a match needs two kinds of evidence

[CollegePilot](https://collegepilot.app/) advertises explained matches. [Naviance](https://ps.powerschool-docs.com/naviance-student/latest/college-research-tools) shows a breakdown by criterion. [ChatGPT College Planner](https://help.openai.com/en/articles/20001603-using-college-planner-in-chatgpt) links to sources for application requirements. CollegeIQ can bring the student's experience and the institution's published information together in one editable explanation.

**Test** whether a junior can point to the personal record, inspect the official program source, describe a tradeoff and name one unanswered question. A source confirming a course exists does not establish that every undergraduate can take it.

### 3. Changed interests should change the guidance

[Scoir](https://help.scoir.com/article/thrcjtnpj9-create-a-resume) shows the value of reusing experiences. [CollegeVine](https://www.collegevine.com/admissions-calculator) offers improvement suggestions based on profile information. CollegeIQ can use those ideas to help students reconsider a choice.

**Test** whether a student can see which saved reasons need review after a change, keep earlier reflections and revise a goal without losing prior work. Only flag the reasons affected by the change.

## A walkthrough to test before building

Use Maya from the product plan. All school and program details below are fictional.

| Moment | Student action | Expected response |
| --- | --- | --- |
| Freshman fall | Maya likes maps and has limited free time after soccer. | Offer a small mapping project she can do after practice. Let her choose a different activity. |
| Sophomore spring | She records that interviewing teammates about transportation was more interesting than writing code. | Preserve the project and suggest exploring urban planning alongside data science. Ask what she wants to investigate. |
| Junior fall | She saves Lakeview's community mapping studio as a reason to apply. | Show the project reflection beside the catalog entry. Flag eligibility as unknown until confirmed. |
| Junior winter | A revised catalog restricts the studio to graduate students. | Flag the saved reason, explain the restriction and invite her to replace it or reconsider Lakeview. Keep unrelated reasons intact. |

The last step is the most informative demo. Students should be able to explain why their recommendation changed and decide for themselves whether the school stays on the list.

## Implications for the next planning discussion

| Priority to consider | Rationale |
| --- | --- |
| Prototype the term check-in and the editable college comparison first | Together they test whether records collected in grade 9 become useful decisions in grade 11. |
| Include a small number of programs with reviewed sources and dates | This makes it possible to test eligibility, uncertainty and corrections before expanding coverage. |
| Let students start with guided manual entry | Test the value of the guidance before investing in transcript extraction. Revisit if entry effort prevents completion. |
| Defer odds prediction, essay editing and a full application deadline tracker | These address different questions from the one the first walkthrough needs to answer. |

These are proposals for review. The next research question is whether students find the comparison useful enough to keep their records current. Test that with a freshman who is undecided, a sophomore who has changed interests and a junior who already has a shortlist.
