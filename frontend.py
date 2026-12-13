"""Presentation helpers shared across the student workspace."""
from base64 import b64encode
from html import escape
from pathlib import Path
import streamlit as st

ASSETS = Path(__file__).parent / "assets"
LOGO = """<div class="brand"><svg viewBox="0 0 40 40" aria-hidden="true">
<rect width="40" height="40" rx="12" fill="#00695c"/>
<path d="M6 16 20 9l14 7-14 7z" fill="#fce5b0"/>
<path d="M11 21v6l9 4 9-4v-6l-9 4z" fill="white"/>
<path d="M33 17v9" stroke="#fce5b0" stroke-width="2"/></svg><div>College<b>IQ</b></div></div>"""
ICONS = [
    ("#def5ea","#136950","M21 12a9 9 0 1 1-4-7M8 11l4 4 9-10"),
    ("#e3edff","#315a9d","M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14"),
    ("#ffefd5","#915616","M6 4h12v5a6 6 0 0 1-12 0zM6 6H2q0 6 5 6m11-6h4q0 6-5 6m-5 3v5m-5 0h10"),
    ("#eee8fc","#71509e","M5 4q0-1 1-1h12q1 0 1 1v17l-7-5-7 5z"),
]


def styles():
    scene = b64encode((ASSETS / "campus.svg").read_bytes()).decode()
    css = (ASSETS / "style.css").read_text()
    st.markdown(f'<style>:root{{--scene:url("data:image/svg+xml;base64,{scene}")}}{css}</style>',unsafe_allow_html=True)


def hero(label, title, text):
    st.markdown(f'<div class="label">{escape(label)}</div><div class="hero-title">{escape(title)}</div>'
                f'<div class="context">{escape(text)}</div>', unsafe_allow_html=True)


def identity(data):
    name = escape(data["name"])
    st.markdown(f'<div class="profile"><span>{escape(data["name"][0].upper())}</span>'
                f'<div>{name}<small>Grade {data["grade"]}</small></div></div>',unsafe_allow_html=True)


def overview(d):
    done = sum(g["status"]=="Complete" for g in d["goals"])
    stats = [(done,"Goals completed"),(len(d["courses"]),"Courses"),
             (len(d["activities"]),"Activities"),(len(d["favorites"]),"Saved colleges")]
    cards = []
    for (n,label),(bg,color,path) in zip(stats,ICONS):
        cards.append(f'<div><svg viewBox="0 0 24 24" aria-hidden="true" style="background:{bg}" '
                     f'fill="none" stroke="{color}" stroke-linejoin="round" stroke-linecap="round" '
                     f'stroke-width="1.8"><path d="{path}"/></svg><strong>{n}</strong>{label}</div>')
    st.markdown('<div class="stats">'+''.join(cards)+'</div>',unsafe_allow_html=True)
    entries = []
    if d["activities"]:
        activity=d["activities"][-1]
        entries.append((activity["title"],f'Activity · Grade {activity["grade"]}'))
    if d["courses"]:
        course=d["courses"][-1]
        entries.append((course["course"],f'Grade {course["year"]} · {course["result"]}'))
    if d["favorites"]:
        entries.append((d["favorites"][-1],"Saved college"))
    if d["interests"]:
        entries.append((" · ".join(d["interests"]),"Interests"))
    if entries:
        rows = "".join(f'<div class="entry"><div>{escape(name)}</div><small>{escape(info)}</small></div>' for name,info in entries)
        st.markdown(f'<div class="sheet"><h3>Profile highlights</h3>{rows}</div>',unsafe_allow_html=True)
