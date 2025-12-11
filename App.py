# App.py
import streamlit as st
import pandas as pd
from datetime import date, timedelta

# -----------------------
# Page config
# -----------------------
st.set_page_config(page_title="30-Day Article I Learning Plan", layout="wide")

# -----------------------
# FULL 30-DAY PLAN (detailed)
# -----------------------
PLAN = [
    {"day": 1, "title": "Overview: Article I — structure & purpose",
     "objective": "Understand Article I's place in the Constitution and the broad powers it grants Congress.",
     "activity": "Read Article I in full (all sections). Then read a short plain-language summary (e.g., a reputable civics guide or library summary).",
     "reflection": "In one paragraph, summarize the main purpose of Article I and why the Framers prioritized legislative power."},

    {"day": 2, "title": "Bicameralism: House & Senate basics",
     "objective": "Learn the reasons for a two-chamber legislature and how the House and Senate complement each other.",
     "activity": "Study the structural differences (size, term length, constituencies). Read a short explainer on bicameralism.",
     "reflection": "Why might the Framers choose bicameralism? List 3 practical effects on lawmaking."},

    {"day": 3, "title": "Section 2: The House — composition & elections",
     "objective": "Study Section 2: apportionment, qualifications, and terms for Representatives.",
     "activity": "Read Section 2 text and a plain-language breakdown. Note the age, citizenship, and residency requirements.",
     "reflection": "Why are House terms short (2 years)? How does that affect representation?"},

    {"day": 4, "title": "Apportionment, census & districting",
     "objective": "Understand how seats are apportioned, role of the census, and basics of redistricting.",
     "activity": "Read the apportionment clause and find a recent explanation about how the census influences House seats.",
     "reflection": "Describe one benefit and one problem that arises from apportionment/districting."},

    {"day": 5, "title": "Section 3: The Senate — terms, classes, and roles",
     "objective": "Understand why Senators have longer terms and are divided into classes; learn Senate-specific powers (treaties, confirmations).",
     "activity": "Read Section 3 and a summary of Senate powers (advice & consent).",
     "reflection": "How do Senate terms and staggered elections change legislative incentives?"},

    {"day": 6, "title": "Qualifications & removal; impeachment fundamentals",
     "objective": "Know member qualifications and the Constitution's impeachment framework.",
     "activity": "Read impeachment-related clauses and an accessible case study about impeachment history.",
     "reflection": "How do impeachment rules balance politics and constitutional accountability?"},

    {"day": 7, "title": "How a bill becomes law — introduction & committees",
     "objective": "Follow a bill's first steps: drafting, introduction, committee referral and markup.",
     "activity": "Trace a recent bill's path (use Congress.gov or similar); note committee actions.",
     "reflection": "What do committees control about whether a bill advances?"},

    {"day": 8, "title": "How a bill becomes law — floor, conference, veto",
     "objective": "Understand floor votes, conference committees, and presidential signature/veto.",
     "activity": "Map the remaining steps after committee: floor votes, reconciliation, conference, presidential action.",
     "reflection": "Where do most bills die — and why?"},

    {"day": 9, "title": "Origination Clause & revenue bills",
     "objective": "Study the rule that revenue bills must originate in the House and its rationale.",
     "activity": "Read the Origination Clause and find an example where origination mattered in practice.",
     "reflection": "Why give the House control of revenue origination?"},

    {"day":10, "title": "Enumerated powers (overview)",
     "objective": "Survey the explicit powers granted to Congress (tax, spend, interstate commerce, war, etc.).",
     "activity": "List the major enumerated powers from Article I and pick 3 to research briefly.",
     "reflection": "Which enumerated power seems most consequential today and why?"},

    {"day":11, "title": "Commerce Clause deep dive",
     "objective": "Study the commerce power's text, history, and how courts have interpreted it.",
     "activity": "Read summaries of key cases (e.g., Gibbons v. Ogden, Wickard v. Filburn, U.S. v. Lopez).",
     "reflection": "How has the Commerce Clause expanded or limited federal power historically?"},

    {"day":12, "title": "Taxing & spending powers",
     "objective": "Understand Congress's power to tax and spend 'for the general welfare.'",
     "activity": "Read the taxing/spending clauses and a modern analysis of the 'general welfare' interpretation.",
     "reflection": "How can vague wording like 'general welfare' affect policy-making?"},

    {"day":13, "title": "Borrowing, coinage & bankruptcy",
     "objective": "Review financial powers: borrow money, coin money, regulate bankruptcies.",
     "activity": "Find how these powers map onto modern institutions (Treasury, Federal Reserve, bankruptcy courts).",
     "reflection": "Why centralize these powers in Congress?"},

    {"day":14, "title": "Postal service, patents, and copyrights",
     "objective": "Learn Article I powers related to infrastructure and intellectual property.",
     "activity": "Read clauses on postal service and intellectual property; review the purpose of promoting 'progress'.",
     "reflection": "How do patent/copyright powers encourage innovation?"},

    {"day":15, "title": "Declare war & militia powers",
     "objective": "Examine the formal power to declare war and Congress’s militia-related authorities.",
     "activity": "Compare constitutional text with modern practice (Presidential war powers vs Congress).",
     "reflection": "Where are tensions between Congress and the President over military action?"},

    {"day":16, "title": "Necessary and Proper Clause (elastic clause)",
     "objective": "Understand how this clause allows Congress to enact laws to execute enumerated powers.",
     "activity": "Read the clause and a digestible summary of McCulloch v. Maryland and later cases.",
     "reflection": "What is the balance between implied powers and limits?"},

    {"day":17, "title": "Limits on states & privileges",
     "objective": "Study Article I restrictions on states (e.g., coining money, treaties) and related clauses.",
     "activity": "List the state prohibitions and find historical reasons for them.",
     "reflection": "How do those limits promote a coherent national policy?"},

    {"day":18, "title": "Titles of nobility & emoluments",
     "objective": "Learn about prohibitions on titles of nobility and accepting foreign emoluments.",
     "activity": "Read the relevant clauses and a short article on the emoluments clause’s modern relevance.",
     "reflection": "Why did the Framers include these provisions?"},

    {"day":19, "title": "Rules, journals & Congressional Record",
     "objective": "Understand internal record-keeping: journal requirements and the Congressional Record's role.",
     "activity": "View how the Congressional Record documents proceedings and why transparency matters.",
     "reflection": "How does a public record shape accountability?"},

    {"day":20, "title": "Expulsion, discipline & ethics",
     "objective": "Study how each chamber disciplines members: censure, expulsion, and ethics committees.",
     "activity": "Review a historical expulsion case and an ethics report summary.",
     "reflection": "What standards should apply to congressional discipline?"},

    {"day":21, "title": "Elections & vacancies",
     "objective": "Learn constitutional rules for timing of elections and filling vacancies.",
     "activity": "Read the relevant clauses and look up examples of special elections or appointments.",
     "reflection": "How do vacancy rules affect representation and governance?"},

    {"day":22, "title": "Privileges & compensations",
     "objective": "Understand member compensation, speech and debate privileges, and immunity protections.",
     "activity": "Read the Speech or Debate Clause and examples of how it's used to shield legislative acts.",
     "reflection": "Why are speech protections important for legislators?"},

    {"day":23, "title": "Impeachment in practice",
     "objective": "Study historical impeachments, constitutional text, and the political dynamics behind them.",
     "activity": "Compare constitutional procedure to summaries of past impeachment cases.",
     "reflection": "Is impeachment primarily a legal or political instrument? Explain."},

    {"day":24, "title": "Congressional oversight & investigations",
     "objective": "Understand oversight powers, investigative authority, and subpoena power.",
     "activity": "Read a primer on congressional oversight and a notable oversight investigation summary.",
     "reflection": "When is oversight protective of the public interest vs politically motivated?"},

    {"day":25, "title": "Checks and balances with other branches",
     "objective": "Map the ways Article I checks the executive and judiciary (confirmation, impeachment, appropriations).",
     "activity": "List checks and provide concrete examples of each in modern practice.",
     "reflection": "Which check do you think is most effective today and why?"},

    {"day":26, "title": "Evolving jurisprudence & landmark cases",
     "objective": "Survey Supreme Court cases that shaped Article I powers (e.g., McCulloch, Gibbons, Wickard, Lopez).",
     "activity": "Read short case summaries for 3 landmark cases and how they changed federal authority.",
     "reflection": "How have courts expanded or limited congressional powers?"},

    {"day":27, "title": "Modern issues & debates",
     "objective": "Connect Article I to contemporary debates: commerce regulation, emergency powers, surveillance, and federal spending.",
     "activity": "Pick a current policy area and trace the constitutional authority Congress relies on.",
     "reflection": "Does the Constitution clearly authorize Congress to act in this policy area? Why or why not?"},

    {"day":28, "title": "Synthesis: How Article I shapes policy",
     "objective": "Integrate the month’s learning: structure, powers, limits, and real-world implications.",
     "activity": "Write a one-page synthesis connecting Article I to a chosen policy example (economy, civil liberties, or national defense).",
     "reflection": "What is the most important takeaway about Article I’s role in American government?"},

    {"day":29, "title": "Teach-back & peer discussion",
     "objective": "Consolidate knowledge through teaching and discussion.",
     "activity": "Present a 10-minute teach-back to a peer or record a 5-minute video explaining a topic you learned.",
     "reflection": "What questions did your audience ask and what gaps did that reveal?"},

    {"day":30, "title": "Final assessment, next steps & resources",
     "objective": "Review progress, assess learning outcomes, and plan further study.",
     "activity": "Take a self-quiz, export your notes, and create a 90-day follow-up reading plan or resource list.",
     "reflection": "Set three concrete next learning goals and list resources you'll use to reach them."},
]

# -----------------------
# SESSION KEYS INITIALIZATION (safe pattern)
# -----------------------
# We'll store each day's progress and notes directly in st.session_state using per-day keys.
for d in range(1, 31):
    prog_key = f"progress_day_{d}"
    notes_key = f"notes_day_{d}"
    if prog_key not in st.session_state:
        st.session_state[prog_key] = False
    if notes_key not in st.session_state:
        st.session_state[notes_key] = ""

# Global UI keys
if "start_date" not in st.session_state:
    st.session_state.start_date = date.today()

# -----------------------
# HELPERS
# -----------------------
def build_progress_dataframe():
    rows = []
    for item in PLAN:
        d = item["day"]
        rows.append({
            "Day": d,
            "Title": item["title"],
            "Completed": st.session_state[f"progress_day_{d}"],
            "Notes": st.session_state[f"notes_day_{d}"]
        })
    return pd.DataFrame(rows)

def render_week_header(week_num):
    st.markdown(
        f"<h3 style='margin-top:28px'>Week {week_num}</h3><hr/>",
        unsafe_allow_html=True
    )

# -----------------------
# SIDEBAR CONTROLS & STATS
# -----------------------
st.sidebar.title("Controls & Export")
start_date = st.sidebar.date_input("Plan start date", value=st.session_state.start_date)
st.session_state.start_date = start_date

progress_df = build_progress_dataframe()
completed_count = int(progress_df["Completed"].sum())
pct = int((completed_count / len(PLAN)) * 100)

st.sidebar.metric("Progress", f"{completed_count}/{len(PLAN)}")
st.sidebar.progress(pct / 100)

if st.sidebar.button("Mark all complete"):
    for d in range(1, 31):
        st.session_state[f"progress_day_{d}"] = True

if st.sidebar.button("Reset all progress"):
    for d in range(1, 31):
        st.session_state[f"progress_day_{d}"] = False
        st.session_state[f"notes_day_{d}"] = ""

csv_bytes = build_progress_dataframe().to_csv(index=False).encode("utf-8")
st.sidebar.download_button("Download progress CSV", csv_bytes, "article1_progress.csv", "text/csv")

if st.sidebar.button("Show printable full plan"):
    # will set a flag to show below
    st.session_state["show_printable"] = True
else:
    if "show_printable" not in st.session_state:
        st.session_state["show_printable"] = False

# -----------------------
# PAGE HEADER: Today's Task
# -----------------------
st.title("📜 30-Day Article I — Checklist Learning Plan")
st.write("Daily tasks focused on reading, analysis, and reflection for studying Article I of the U.S. Constitution.")

days_since_start = (date.today() - start_date).days
if days_since_start < 0:
    days_since_start = 0
if days_since_start > 29:
    days_since_start = 29
today_task = PLAN[days_since_start]

st.markdown("### Today's Suggested Task")
st.info(
    f"**Day {today_task['day']}: {today_task['title']}**\n\n"
    f"**Objective:** {today_task['objective']}\n\n"
    f"**Activity:** {today_task['activity']}\n\n"
    f"**Reflection:** {today_task['reflection']}"
)

# -----------------------
# MAIN CHECKLIST (with safe widget keys)
# -----------------------
st.markdown("---")
st.header("Daily Checklist (expand each day for details)")

# show weeks (1-4 and then days 29-30 if they exist)
week_ranges = [
    (1, range(1, 8)),
    (2, range(8, 15)),
    (3, range(15, 22)),
    (4, range(22, 29)),
    (5, range(29, 31))
]

for week_num, days in week_ranges:
    render_week_header(week_num)
    for d in days:
        item = PLAN[d - 1]
        prog_key = f"progress_day_{d}"
        notes_key = f"notes_day_{d}"

        with st.expander(f"Day {d}: {item['title']}", expanded=(d == days_since_start + 1)):
            st.write(f"**Objective:** {item['objective']}")
            st.write(f"**Activity:** {item['activity']}")
            st.write(f"**Reflection prompt:** {item['reflection']}")
            # Checkbox uses per-day key directly. No later manual assignment to this key in the same run.
            st.checkbox("Mark Complete", key=prog_key)
            # Notes textarea uses its own key
            st.text_area("Notes / Reflection (saved automatically)", key=notes_key, height=140)

# -----------------------
# Weekly Summaries
# -----------------------
st.markdown("---")
st.header("Weekly Summary & Quick Stats")
for week_num, days in week_ranges:
    with st.expander(f"Week {week_num} summary"):
        sub_df = progress_df[progress_df["Day"].isin(list(days))]
        if sub_df.empty:
            st.write("No days in this week.")
        else:
            st.dataframe(sub_df, use_container_width=True)

# -----------------------
# Achievements & Certificate
# -----------------------
st.markdown("---")
st.header("Achievements")
if pct >= 25:
    st.success("⭐ Quarter complete (25%+). Keep it up!")
if pct >= 50:
    st.success("🌟 Halfway there (50%+). Great momentum!")
if pct >= 75:
    st.success("🔥 Almost done (75%+). You're close!")
if pct == 100:
    st.balloons()
    st.success("🏆 Completed all 30 days — Excellent work!")

if pct == 100:
    st.markdown("### Certificate of Completion (Preview)")
    st.markdown(
        f"""
        <div style='border:3px solid #333; padding:24px; border-radius:8px; text-align:center;'>
        <h1>Certificate of Completion</h1>
        <p><strong>30-Day Article I Study Program</strong></p>
        <p>This certifies that the participant has completed the 30-day study plan for Article I of the U.S. Constitution.</p>
        <p>Date completed: {date.today().strftime('%B %d, %Y')}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# -----------------------
# Export, Printable Views, and Quick Actions
# -----------------------
st.markdown("---")
st.header("Export & Printable Views")

if st.button("Download full plan as CSV"):
    csv = pd.DataFrame(PLAN).to_csv(index=False).encode("utf-8")
    st.download_button("Download Plan CSV", csv, "article1_plan.csv", "text/csv")

# Printable full plan table
if st.session_state.get("show_printable", False):
    st.markdown("### Printable — Full 30-Day Plan")
    printable_df = pd.DataFrame(PLAN)
    st.dataframe(printable_df, use_container_width=True)

# Export notes as CSV
if st.button("Download notes & progress"):
    df = build_progress_dataframe()
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download Notes+Progress", csv, "article1_progress_notes.csv", "text/csv")

# Quick progress chart (simple)
st.markdown("---")
st.header("Progress Visualization")
chart_df = build_progress_dataframe().groupby("Completed").size().reset_index(name="count")
# Ensure both False and True rows exist for nicer charting
if True not in chart_df["Completed"].values:
    chart_df = pd.concat([chart_df, pd.DataFrame([{"Completed": True, "count": 0}])], ignore_index=True)
if False not in chart_df["Completed"].values:
    chart_df = pd.concat([chart_df, pd.DataFrame([{"Completed": False, "count": 0}])], ignore_index=True)
chart_df["label"] = chart_df["Completed"].map({False: "Incomplete", True: "Complete"})
st.bar_chart(chart_df.set_index("label")["count"])

# -----------------------
# Footer & Next Steps
# -----------------------
st.markdown("---")
st.write("### Next steps / ideas")
st.write(
    "- Add short quizzes after each week to test retention.\n"
    "- Integrate a cloud backend (Google Sheets, Firebase) for persistence across devices.\n"
    "- Add optional links to primary sources (e.g., Congress.gov, Oyez case summaries) for each day.\n"
)

st.caption("This app stores progress in your browser session state. Use the download buttons to export your notes and progress for long-term storage.")
