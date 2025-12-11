# app.py
import streamlit as st
import pandas as pd
from datetime import date, timedelta

st.set_page_config(page_title="30-Day Article I Checklist", layout="wide")

# --- 30-day plan data -------------------------------------------------------
PLAN = [
    {"day": 1, "title": "Overview: Article I structure & purpose",
     "objective": "Understand Article I's place in the Constitution and what it governs.",
     "activity": "Read Article I (all sections) + skim a plain-language summary.",
     "reflection": "What is the main purpose of Article I?"},
    {"day": 2, "title": "Bicameralism: House & Senate basics",
     "objective": "Learn why Congress is split into two chambers.",
     "activity": "Compare roles and composition of House vs Senate.",
     "reflection": "How do differences affect legislation?"},
    {"day": 3, "title": "Section 2: The House of Representatives",
     "objective": "Study House composition, elections, and terms.",
     "activity": "Read Section 2 and note qualification requirements.",
     "reflection": "Why short terms for Representatives?"},
    {"day": 4, "title": "Apportionment & census",
     "objective": "Understand how seats are apportioned and why the census matters.",
     "activity": "Read apportionment clauses; look up recent census role.",
     "reflection": "How does apportionment shape representation?"},
    {"day": 5, "title": "Section 3: The Senate",
     "objective": "Learn Senate terms, classes, and role in treaties & confirmations.",
     "activity": "Read Section 3, compare Senate vs House powers.",
     "reflection": "Why staggered terms for Senators?"},
    {"day": 6, "title": "Qualifications & removal",
     "objective": "Know constitutional qualifications for members and impeachment basics.",
     "activity": "Read impeachment clauses and removal rules.",
     "reflection": "What are implications of impeachment language?"},
    {"day": 7, "title": "How a bill becomes law — Part 1",
     "objective": "Follow the legislative process from introduction to committee.",
     "activity": "Trace a sample bill's path (real example or mock).",
     "reflection": "What role do committees play?"},
    {"day": 8, "title": "How a bill becomes law — Part 2",
     "objective": "Learn floor action, conference committees, presidential signature/ veto.",
     "activity": "Map steps after committee to enactment or veto.",
     "reflection": "Where are most delays/frictions?"},
    {"day": 9, "title": "Revenue bills & origination clause",
     "objective": "Understand the rule that revenue bills must start in the House.",
     "activity": "Read the Origination Clause and contemporary examples.",
     "reflection": "Why place revenue origination in the House?"},
    {"day":10, "title": "Enumerated powers of Congress (Intro)",
     "objective": "See the list of explicit powers Congress holds.",
     "activity": "Read clause-by-clause listing of powers (tax, borrow, commerce...).",
     "reflection": "Which powers seem most influential today?"},
    {"day":11, "title": "Commerce Clause deep dive",
     "objective": "Study the commerce power and its historical reach.",
     "activity": "Read key cases/summaries on Commerce Clause.",
     "reflection": "How has commerce power expanded/contracted over time?"},
    {"day":12, "title": "Taxing & spending powers",
     "objective": "Understand Congress's power to tax and spend for general welfare.",
     "activity": "Compare the text with notable fiscal policy examples.",
     "reflection": "Where does 'general welfare' limit or enable Congress?"},
    {"day":13, "title": "Borrowing, bankruptcy, and coinage",
     "objective": "Review financial powers: borrow, coin money, establish bankruptcy laws.",
     "activity": "Note modern agencies/roles tied to these powers.",
     "reflection": "How do these powers shape national policy?"},
    {"day":14, "title": "Postal service, patents, copyrights",
     "objective": "See the non-legislative but significant powers to promote science and arts.",
     "activity": "Look at how patents/copyrights respond to innovation.",
     "reflection": "How does IP policy connect to congressional powers?"},
    {"day":15, "title": "War powers & militia",
     "objective": "Study Congress's role re: declarations of war and militia.",
     "activity": "Compare constitutional language with modern war powers practice.",
     "reflection": "What tensions exist between Congress and the President?"},
    {"day":16, "title": "Necessary and Proper Clause",
     "objective": "Understand the elastic clause and its interpretation.",
     "activity": "Read the clause and a landmark case (e.g., McCulloch v. Maryland summary).",
     "reflection": "Why is this clause so central to federal power?"},
    {"day":17, "title": "Limits on states; privileges & immunities",
     "objective": "Note restrictions Article I places on states.",
     "activity": "Read clauses restricting states (e.g., coining money, treaties).",
     "reflection": "How do the restrictions preserve federal unity?"},
    {"day":18, "title": "Titles of nobility & emoluments",
     "objective": "Learn about restrictions like titles of nobility and acceptances from foreign states.",
     "activity": "Read relevant clauses and recent debates (summary-level).",
     "reflection": "Why were these clauses included by the Framers?"},
    {"day":19, "title": "Rules, journals, and congressional record",
     "objective": "Understand internal House/Senate procedural rules and record keeping.",
     "activity": "Look at how journals and the Congressional Record are used.",
     "reflection": "How do transparency and procedure interact?"},
    {"day":20, "title": "Expulsion, discipline & ethics",
     "objective": "Study member discipline: expulsion and other checks.",
     "activity": "Review historical expulsions or ethics cases (summaries).",
     "reflection": "What standards should apply to congressional discipline?"},
    {"day":21, "title": "Elections & vacancies",
     "objective": "Learn constitutional rules for filling vacancies and timing of elections.",
     "activity": "Read the clauses and examples of special elections or appointments.",
     "reflection": "How do vacancy rules affect representation?"},
    {"day":22, "title": "Privileges & compensations",
     "objective": "Understand compensation, immunities, and privilege of members.",
     "activity": "Read clauses about speech or debate and compensation.",
     "reflection": "Why protect speech and debate in Congress?"},
    {"day":23, "title": "Impeachment in practice",
     "objective": "Study historical impeachments and constitutional text for process.",
     "activity": "Compare the constitutional framework with a real impeachment case summary.",
     "reflection": "How does impeachment function as a political and constitutional tool?"},
    {"day":24, "title": "Congressional oversight",
     "objective": "Understand oversight and investigatory powers of Congress.",
     "activity": "Read about investigative committees and oversight examples.",
     "reflection": "When is oversight effective vs. politically motivated?"},
    {"day":25, "title": "Checks and balances with other branches",
     "objective": "Map Article I's checks on the executive and judiciary.",
     "activity": "List powers (confirmation, impeachment, appropriations) and examples.",
     "reflection": "Which check is most important today?"},
    {"day":26, "title": "Evolving jurisprudence & landmark cases",
     "objective": "Survey Supreme Court cases interpreting Article I powers.",
     "activity": "Read summaries of 3 key cases affecting congressional power.",
     "reflection": "How has court interpretation shifted federal power?"},
    {"day":27, "title": "Modern issues & debates",
     "objective": "Relate Article I to current debates (commerce, emergency powers, surveillance).",
     "activity": "Pick a current policy and trace constitutional authority relied upon.",
     "reflection": "Does the Constitution clearly support the modern use of this power?"},
    {"day":28, "title": "Synthesis: How Article I shapes policy",
     "objective": "Integrate what you've learned about structure, powers, and checks.",
     "activity": "Write a one-page summary connecting Article I to real policy outcomes.",
     "reflection": "What surprised you most after 4 weeks?"},
    {"day":29, "title": "Teach-back & discussion",
     "objective": "Consolidate knowledge by teaching or discussing a topic.",
     "activity": "Present or discuss a chosen Article I topic with a friend or group.",
     "reflection": "What gaps in your understanding were exposed?"},
    {"day":30, "title": "Final assessment & next steps",
     "objective": "Review progress, plan further study and resources.",
     "activity": "Take a self-quiz, export checklist, set goals for deeper study.",
     "reflection": "What are your next 3 learning goals on this topic?"},
]

# --- Helpers ----------------------------------------------------------------
def get_plan_df(state):
    rows = []
    for item in PLAN:
        d = item.copy()
        completed = state.get(f"day_{item['day']}_done", False)
        d["completed"] = completed
        rows.append(d)
    return pd.DataFrame(rows)

# --- UI ---------------------------------------------------------------------
st.title("30-Day Article I — Checklist Learning Plan")
st.markdown("A focused, day-by-day plan to understand Article I (the legislative article) of the U.S. Constitution.")

# Sidebar controls
st.sidebar.header("Controls & Progress")
start_date = st.sidebar.date_input("Start date for plan", value=date.today() - timedelta(days=0))
show_only_incomplete = st.sidebar.checkbox("Show only incomplete days", value=False)
if "reset_all" not in st.session_state:
    st.session_state.reset_all = False

# Initialize session_state for each day if not present
for item in PLAN:
    key = f"day_{item['day']}_done"
    if key not in st.session_state:
        st.session_state[key] = False

# Progress summary
df = get_plan_df(st.session_state)
total = len(df)
completed_count = int(df["completed"].sum())
pct = int((completed_count / total) * 100)
st.sidebar.subheader("Progress")
st.sidebar.progress(pct / 100)
st.sidebar.write(f"Completed: **{completed_count}** / {total} ({pct}%)")

# Quick actions
col_a, col_b = st.sidebar.columns(2)
if col_a.button("Mark all complete"):
    for item in PLAN:
        st.session_state[f"day_{item['day']}_done"] = True
    st.experimental_rerun()
if col_b.button("Reset all"):
    for item in PLAN:
        st.session_state[f"day_{item['day']}_done"] = False
    st.experimental_rerun()

# Today's highlighted task
days_since_start = (date.today() - start_date).days
if days_since_start < 0:
    days_since_start = 0
today_index = min(days_since_start, len(PLAN)-1)
st.markdown("---")
st.subheader(f"Today's suggested task — Day {PLAN[today_index]['day']}: {PLAN[today_index]['title']}")
st.write("**Objective:**", PLAN[today_index]['objective'])
st.write("**Activity:**", PLAN[today_index]['activity'])
st.write("**Reflection prompt:**", PLAN[today_index]['reflection'])
st.markdown("---")

# Main checklist display
st.header("30-Day Checklist")
cols = st.columns((1, 3, 3, 2, 1))
cols[0].markdown("**Day**")
cols[1].markdown("**Title**")
cols[2].markdown("**Activity / Objective**")
cols[3].markdown("**Reflection**")
cols[4].markdown("**Done**")

for item in PLAN:
    if show_only_incomplete and st.session_state.get(f"day_{item['day']}_done", False):
        continue
    c1, c2, c3, c4, c5 = st.columns((1, 3, 3, 2, 1))
    c1.write(item["day"])
    c2.write(f"**{item['title']}**")
    c3.write(f"*{item['objective']}*\n\n{item['activity']}")
    c4.write(item['reflection'])
    key = f"day_{item['day']}_done"
    checked = c5.checkbox("✅", key=key, value=st.session_state.get(key, False))
    st.session_state[key] = checked

st.markdown("---")

# Export / printable view
st.header("Export & Printable Checklist")
export_df = get_plan_df(st.session_state).drop(columns=["objective", "activity", "reflection"], errors="ignore")
export_df = export_df.rename(columns={"title": "Title", "completed": "Completed", "day": "Day"})
export_csv = export_df.to_csv(index=False).encode("utf-8")
st.download_button("Download progress CSV", export_csv, file_name="article1_30day_progress.csv", mime="text/csv")

# Printable full plan
if st.button("Show printable full plan"):
    printable = pd.DataFrame(PLAN)
    st.dataframe(printable.style.hide_index())

st.markdown("---")
st.info("Tip: Use the Start date to align the plan with your schedule. Click 'Mark all complete' to mark everything done if you are reviewing quickly.")

st.caption("Created for focused study: day-by-day tasks, reflection prompts, and exportable progress. Customize the PLAN list in the code to adapt topics or deepen activities.")
