# CollegeIQ
A college counseling application for high school students

## Local walkthrough

Install uv, then run `uv run --frozen streamlit run app.py` in this folder.
Open [the local app](http://127.0.0.1:8501) and follow [Test as Aarav](docs/test-as-aarav.md).
Use the fictional PDFs in [test-kit](test-kit). This single-user prototype stores confirmed records in .local/demo.json without authentication. Do not expose the server or upload real records.

Run `uv run --frozen python test_walkthrough.py` for an isolated Streamlit test, or `uv run --frozen python make_kit.py` to regenerate the sample PDFs.
