# Test CollegeIQ as Aarav

Use the fictional records in this kit. Run one browser tab at a time. Everything shares a single local student profile. No account, API key or external college service is required.

## Open the app

Open [CollegeIQ locally](http://127.0.0.1:8501). If it is stopped, run `uv run --frozen streamlit run app.py` from the CollegeIQ folder. To restart the story, open **My profile → Account settings**, confirm deletion and click **Delete profile**. This deletes the local practice record.

Use the four PDFs in the project's test-kit folder. You will upload the actual files using Browse files. Open each PDF in Preview first to compare it with the proposed import.

## Grade 9 · Start with soccer

1. Choose **Continue to profile**. Enter Aarav, grade 9, AI, Soccer, Math, Robotics and one hour. Save. The dashboard should show zero courses, activities and saved colleges.
2. Click **Add to roadmap**. Click **Mark complete** on the dashboard and check that one goal is complete.
3. In **Academics**, deliberately upload [project.pdf](../test-kit/project.pdf). Expect no supported courses. Cancel. Upload [grade-9.pdf](../test-kit/grade-9.pdf). Expect four draft courses. Cancel once and verify the confirmed count stays zero. Upload it again and confirm. Expect four courses and one math year.
4. In **Activities**, upload **project.pdf**. Check that the title reads “Ball or cone?” and the result includes 8 of 10 on grass and 4 of 10 in the gym. Enter “PRIVATE TEST — Maybe it learned the floor” as the private reflection. Save the activity.
5. Open **AI counselor**, choose the ten-minute question and save the suggested action. Expect a new results-table goal. Refresh the browser. The saved profile, courses, activity and goals should remain.

## Grade 10 · Correct an import

6. In **My profile**, change grade to 10, add Computer vision and save. In Academics upload [grade-10.pdf](../test-kit/grade-10.pdf). Expect four new courses and four duplicates skipped. This is a cumulative transcript.
7. Leave Geometry as **B?** and click **Confirm import**. Saving should be blocked. Read the registrar note in the PDF. Edit the Geometry grade to **B+** and confirm. Expect eight total courses and two math years.

## Grade 11 · Compare and share

8. Change the profile grade to 11 and save. Upload [grade-11.pdf](../test-kit/grade-11.pdf) under Academics. Expect four new rows and eight duplicates. Confirm. Expect twelve courses and three math years. Upload it again. All twelve should be skipped. Cancel.
9. Optional manual entry test. Add grade 12, Full year, Precalculus, Standard, Planned. Expect thirteen courses, with the completed math count still at three.
10. Open **College explorer**. Save Cedar Bay University and Lakeview Institute. Open **Compare**. Cedar Bay should show three of four math years recorded. Lakeview should flag graduate-only lab access. Both schools are fictional.
11. For Cedar Bay, select the soccer project as supporting evidence. Enter “Testing my classifier in the gym made me want to try an undergraduate computer vision project.” Click **Save reason**.
12. Open **Readiness report**. Leave the fit reason selected. Remove English 9 from the selection and download the readiness PDF. Open the file. Check for the corrected Geometry grade, project results, college reason and senior math question. Search for “PRIVATE TEST” and “English 9”. Neither should appear. If you omit a project entirely, also deselect any fit reason quoting it.
13. Return to Academics and verify English 9 still exists. Report selection changes only the exported copy.

## Limits of this test

The app reads selectable text in the supplied layouts and some simple course-grade lines. Scanned images, arbitrary transcript layouts and OCR are outside this test. Existing records with the same year, term and course name are skipped even if their grades differ. Review corrections manually. The math count uses course names and full-year letter grades for this example only. Guidance is rule-based and the catalog contains four fictional colleges. Never use this for an actual admission decision or upload real student records.
