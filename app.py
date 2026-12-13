"""Single-user local walkthrough. Run with uv run streamlit run app.py."""
import frontend as ui
import streamlit as st
import model as m

st.set_page_config(page_title="CollegeIQ · Student workspace", page_icon="🎓", layout="wide")
s = st.session_state
d = m.load()
pages = ["Welcome", "My profile", "Dashboard", "Academics", "Activities", "AI counselor",
         "College explorer", "Compare", "Roadmap", "Readiness report"]
icons = ["home", "person", "space_dashboard", "school", "trophy", "auto_awesome",
         "explore", "compare_arrows", "route", "description"]
ui.styles()
page = s.setdefault("page", 2 if d else 0)


def go(i, msg=""):
    s.page = i
    s.notice = msg
    st.rerun()


def commit(i, msg="Saved locally"):
    m.save(d)
    go(i, msg)


def nav(label, dest, key):
    if st.button(label, key=key, icon=f":material/{icons[dest]}:", width="stretch",
                 type="primary" if page == dest else "tertiary"):
        go(dest)


if d:
    with st.sidebar:
        st.markdown(ui.LOGO, unsafe_allow_html=True)
        for group, destinations in [("WORKSPACE", [2,8,5]), ("PROFILE", [1,3,4]), ("COLLEGES", [6,7,9])]:
            st.caption(group)
            for i in destinations:
                nav(pages[i], i, f"nav{i}")

        ui.identity(d)


if s.get("notice"):
    st.toast(s.pop("notice"),icon=":material/check_circle:")

if page == 0:
    st.markdown(ui.LOGO, unsafe_allow_html=True)
    with st.container(key="focus"):
        ui.hero("Your college journey", "What are you curious about?", "Explore your interests, track your projects and find colleges that fit you.")
        if st.button("Continue to profile", type="primary",icon=":material/arrow_forward:",icon_position="right"):
            go(1)
    st.stop()

if page == 1:
    if not d:
        st.markdown(ui.LOGO, unsafe_allow_html=True)
    st.title("My profile")
    defaults = d or dict(name="", grade=9, interests=[], hours=1)
    with st.form("profile"):
        name = st.text_input("First name", defaults["name"],max_chars=48)
        grade = st.selectbox("Grade", [9,10,11], index=defaults["grade"]-9)
        choices = ["AI","Soccer","Math","Robotics","Computer vision","Biology","Music","Art","Business","Literature","Engineering","Psychology"]
        interests = st.multiselect("Interests", list(dict.fromkeys(choices+defaults["interests"])),defaults["interests"], accept_new_options=True,placeholder="Search or add an interest")
        hours = st.slider("Hours available each week", 1, 10, defaults["hours"])
        if st.form_submit_button("Save profile", type="primary"):
            if not name.strip():
                st.error("First name is required.")
                st.stop()
            d = d or dict(courses=[], activities=[], goals=[], favorites=[], reasons={})
            d.update(name=name.strip(), grade=grade, interests=interests, hours=hours)
            commit(2)
    if d:
        with st.expander("Account settings"):
            if st.checkbox("Delete my profile and all saved records") and st.button("Delete profile"):
                m.DATA.unlink(missing_ok=True)
                s.clear()
                go(0)
    st.stop()

title, detail = m.suggestion(d)


def add_goal(task):
    if task.strip() and task.strip() not in [g["title"] for g in d["goals"]]:
        d["goals"].append(dict(title=task.strip(), status="Active"))
        commit(8, "Added to your roadmap")
    elif task.strip():
        go(8, "Already on your roadmap")


def read_upload(upload):
    try:
        return m.pdf_lines(upload.getvalue())
    except Exception:
        st.warning("Could not read this file. Use a text PDF up to 10 pages, or enter details manually.")
        return []


def clear_upload():
    s.version = s.get("version",0)+1


if page == 2:
    st.markdown(f'<div class="label">Grade {d["grade"]} &nbsp; / &nbsp; Dashboard</div>', unsafe_allow_html=True)
    st.title(f"Welcome, {d['name']}")
    headline, context, action, destination = m.next_step(d)
    with st.container(key="focus"):
        ui.hero("YOUR NEXT STEP", headline, context)
        if st.button(action, key="next_step", type="primary", icon=":material/arrow_forward:", icon_position="right"):
            if destination == "add":
                d["goals"].append(dict(title=headline, status="Active"))
                commit(2, "Goal added")
            elif destination == "complete":
                next(g for g in d["goals"] if g["status"] == "Active")["status"] = "Complete"
                commit(2, "Goal completed")
            else:
                go(destination)
    st.subheader("Your progress")
    ui.overview(d)
    st.stop()

category = "Academics & activities" if page in (3,4) else "College planning" if page in (6,7,9) else "Workspace"
st.markdown(f'<div class="label">{category.upper()}</div>', unsafe_allow_html=True)
st.title(pages[page])
v = s.get("version",0)
if page == 3:
    st.caption("Text PDF · Up to 5 MB")
    file = st.file_uploader("Upload transcript", type="pdf", key=f"upload{v}")
    courses = d["courses"]
    if file:
        rows = m.transcript(read_upload(file),d["grade"])
        known = {m.identity(r) for r in courses}
        fresh = []
        for r in rows:
            if m.identity(r) not in known:
                fresh.append(r)
                known.add(m.identity(r))
        st.write(f"{len(fresh)} new courses · {len(rows)-len(fresh)} duplicates skipped")
        if not rows:
            st.warning("No course records detected in this PDF.")
        if any("?" in r["result"] for r in fresh):
            st.warning("One or more grades are unclear.")
        draft = []
        for i,r in enumerate(fresh):
            with st.container(border=True):
                key = f"{v}-{file.file_id}-{i}"
                include = st.checkbox(f"Grade {r['year']} · {r['course']}", True, key=key)
                a,b,c = st.columns([3,2,1])
                r["course"] = a.text_input("Course",r["course"],key=key+"c")
                r["level"] = b.text_input("Level",r["level"],key=key+"l")
                r["result"] = c.text_input("Grade",r["result"],key=key+"r").strip()
                st.caption(r["term"])
                if include:
                    draft.append(r)
        if st.button("Confirm import",type="primary",disabled=not draft):
            keys = [m.identity(r) for r in courses+draft]
            if any(not r["course"].strip() or not r["result"] or "?" in r["result"] for r in draft):
                st.error("Correct or deselect uncertain rows.")
            elif len(keys)!=len(set(keys)):
                st.error("Duplicate course. Deselect it to continue.")
            else:
                courses.extend(draft)
                clear_upload()
                commit(3, f"Imported {len(draft)} courses")
        if st.button("Cancel upload"):
            clear_upload()
            go(3)
    with st.expander("Manual entry"):
        with st.form("manual",clear_on_submit=True):
            year = st.selectbox("School year",[9,10,11,12], index=d["grade"]-9)
            term = st.selectbox("Term",["Full year","Fall","Spring"])
            course = st.text_input("Course name")
            level = st.text_input("Course level","Standard")
            result = st.text_input("Grade or status","Planned")
            if st.form_submit_button("Save course") and course.strip():
                row = dict(year=year,term=term,course=course.strip(),level=level,result=result.strip())
                if m.identity(row) in map(m.identity,courses):
                    st.error("Already recorded.")
                else:
                    courses.append(row)
                    commit(3)
    st.subheader(f"Confirmed courses · {len(courses)}")
    if courses:
        st.table(courses)
        with st.expander("Remove a course"):
            idx=st.selectbox("Course to remove",range(len(courses)),format_func=lambda i:f"{courses[i]['year']} · {courses[i]['course']}")
            if st.button("Remove course"):
                courses.pop(idx)
                clear_upload()
                commit(3)
    if "Cedar Bay University" in d["favorites"]:
        st.info("Cedar Bay · Fictional program · "+m.math_status(d))

elif page == 4:
    file=st.file_uploader("Optional project evidence",type="pdf",key=f"project{v}")
    lines=read_upload(file) if file else []
    def field(prefix):
        return next((line[len(prefix):] for line in lines if line.startswith(prefix)), "")
    with st.form(f"activity-{file.file_id if file else 'manual'}",clear_on_submit=True):
        activity=st.text_input("Activity or achievement",field("Project: "))
        note=st.text_area("Result or role",field("Result: "))
        reflection=st.text_area("Private reflection")
        if st.form_submit_button("Save activity",type="primary") and activity.strip():
            d["activities"].append(dict(title=activity.strip(),grade=d["grade"],note=note,reflection=reflection))
            clear_upload()
            commit(4)
    for i,a in enumerate(d["activities"]):
        with st.expander(f"Grade {a['grade']} · {a['title']}"):
            st.write(a["note"])
            st.write("Private reflection",a["reflection"])
            if st.button("Delete activity",key=f"del{i}"):
                d["activities"].pop(i)
                removed = a["title"]+" — "+a["note"]
                d["reasons"] = {k:r for k,r in d["reasons"].items() if r["evidence"] != removed}
                commit(4,"Activity removed. Review your fit reasons.")

elif page == 5:
    st.caption("Offline suggestions · No live AI")
    with st.container(border=True):
        st.caption("PERSONALIZED IDEA")
        st.subheader(title)
        st.write(detail)
    question = st.radio("Ask a follow-up",["Why this project?", "What if I only have ten minutes?", "What should I check before senior year?"])
    task, answer = {
        "Why this project?":(title, detail+" It connects to your interests: "+", ".join(d["interests"])),
        "What if I only have ten minutes?":("Sketch a results table", "List two settings and what you expect to see in each. Keep the full experiment for later."),
        "What should I check before senior year?":("Ask my counselor about math requirements",m.math_status(d)),
    }[question]
    st.info(answer)
    if st.button("Save suggested action"):
        add_goal(task)

elif page == 6:
    st.caption("Fictional colleges")
    query = st.text_input("College, state or major")
    if not any(query.lower() in " ".join((n,*info)).lower() for n,info in m.SCHOOLS.items()):
        st.info("No colleges match your search.")
    for name,info in m.SCHOOLS.items():
        if query.lower() not in " ".join((name,*info)).lower():
            continue
        with st.container(border=True):
            st.subheader(name)
            st.write(" · ".join(info[:2]))
            st.write(info[2])
            saved = name in d["favorites"]
            if st.button("Remove" if saved else "Save college",key=name):
                (d["favorites"].remove if saved else d["favorites"].append)(name)
                commit(6)
    nav("Compare favorites",7,"compare")

elif page == 7:
    st.caption("Fictional programs and requirements")
    options=d["favorites"]
    if not options:
        nav("Explore colleges",6,"explore")
        st.stop()
    selected=st.multiselect("Choose up to two",options,default=options[:2],max_selections=2)
    for col,name in zip(st.columns(2), selected):
        with col.container(border=True):
            state,major,feature,trade=m.SCHOOLS[name]
            st.subheader(name)
            st.caption(state+" · "+major)
            st.write(feature)
            st.warning(trade)
            if name.startswith("Cedar"):
                st.info(m.math_status(d))
            evidence=[a["title"]+" — "+a["note"] for a in d["activities"]]
            old=d["reasons"].get(name,{})
            choices=[""]+evidence
            ev=st.selectbox("Supporting activity",choices,index=choices.index(old.get("evidence","")),key="e"+name)
            reason=st.text_area("Why this fits me",old.get("text",""),key="r"+name)
            if st.button("Save reason",key="s"+name,disabled=not ev or not reason.strip()):
                d["reasons"][name]=dict(evidence=ev,text=reason)
                commit(7)
    nav("Preview report",9,"preview")

elif page == 8:
    if d["goals"]:
        done = sum(g["status"]=="Complete" for g in d["goals"])
        st.progress(done/len(d["goals"]),text=f"{done} of {len(d['goals'])} goals complete")
    with st.form("goal",clear_on_submit=True):
        task=st.text_input("New goal")
        if st.form_submit_button("Add goal"):
            add_goal(task)
    for i,g in enumerate(d["goals"]):
        states=["Active","Deferred","Complete"]
        status=st.selectbox(g["title"],states,index=states.index(g["status"]),key=f"g{i}")
        if status!=g["status"]:
            g["status"]=status
            commit(8)


elif page == 9:
    st.caption("Private reflections excluded")
    sections=[]
    groups={
        "Academics":[f"Grade {r['year']} | {r['course']} | {r['result']}" for r in d["courses"]],
        "Activities":[a["title"]+" - "+a["note"] for a in d["activities"]],
        "College fit (fictional)":[f"{name}: {r['text']} / Evidence: {r['evidence']}" for name,r in d["reasons"].items() if name in d["favorites"]],
        "Roadmap":[g["status"]+" - "+g["title"] for g in d["goals"]],
    }
    for label,items in groups.items():
        if items:
            chosen=st.multiselect(label,items,default=items)
            if chosen:
                sections.append((label,chosen))
    q=st.text_area("Questions for my counselor","Does my senior math plan meet the program requirements?")
    if q:
        sections.append(("Questions",[q]))
    if sections:
        with st.expander("Report preview",expanded=True):
            for heading, lines in sections:
                st.subheader(heading)
                for line in lines:
                    st.text(line)
        st.download_button("Download readiness PDF",m.report(d["name"]+" / Grade "+str(d["grade"])+" readiness",sections),"readiness.pdf","application/pdf",type="primary")
