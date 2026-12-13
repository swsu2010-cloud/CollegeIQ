import tempfile
from pathlib import Path
from unittest.mock import patch
from streamlit.testing.v1 import AppTest
import model as m


def run():
    app=AppTest.from_file("app.py",default_timeout=10).run()
    def check():
        assert not app.exception, app.exception
    def click(label):
        next(b for b in app.button if b.label==label).click().run()
        check()
    def nav(i):
        app.button(key=f"nav{i}").click().run()
        check()
    def upload(name):
        app.file_uploader[0].upload(name,Path("test-kit",name).read_bytes(),"application/pdf").run()
        check()
    click("Continue to profile")
    assert not app.text_input[0].value
    app.text_input[0].set_value("Aarav")
    app.multiselect[0].set_value(["AI","Soccer","Math","Robotics"])
    click("Save profile")
    click("Add to roadmap")
    assert [b.label for b in app.main.button] == ["Mark complete"]
    click("Mark complete")
    assert [b.label for b in app.main.button] == ["Add an activity"]
    assert not app.sidebar.get("download_button")
    nav(3)
    upload("project.pdf")
    click("Cancel upload")
    assert not m.load()["courses"]
    upload("grade-9.pdf")
    click("Confirm import")
    assert len(m.load()["courses"])==4
    nav(4)
    upload("project.pdf")
    app.text_area[-1].set_value("PRIVATE")
    click("Save activity")
    assert m.load()["activities"][0]["title"]=="Ball or cone?"
    for grade in (10,11):
        nav(1)
        app.selectbox[0].select(grade)
        click("Save profile")
        nav(3)
        upload(f"grade-{grade}.pdf")
        if grade==10:
            click("Confirm import")
            assert len(m.load()["courses"])==4
            next(t for t in app.text_input if t.value=="B?").set_value("B+")
        click("Confirm import")
        assert len(m.load()["courses"])==(grade-8)*4
    upload("grade-11.pdf")
    assert next(b for b in app.button if b.label=="Confirm import").disabled
    click("Cancel upload")
    nav(5)
    click("Save suggested action")
    nav(6)
    click("Save college")
    click("Save college")
    nav(7)
    app.selectbox[0].select_index(1)
    app.text_area[0].set_value("I want to study computer vision.").run()
    click("Save reason")
    render=m.report
    with patch.object(m,"report",wraps=render) as gen:
        nav(9)
        pdf=render(*gen.call_args.args)
        text=" ".join(m.pdf_lines(pdf))
        assert "PRIVATE" not in text and "computer vision" in text and "Geometry" in text and "B+" in text
    print("PASS: all screens, PDF uploads, corrections, duplicates, report privacy")


if __name__=="__main__":
    with tempfile.TemporaryDirectory() as folder, patch.object(m,"DATA",Path(folder)/"test.json"):
        run()
