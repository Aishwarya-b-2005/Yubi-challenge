import pandas as pd
import streamlit as st
from src.analyzer import analyze_transcript
from src.storage import initialize_db, save_event, fetch_events
from src.batch import parse_uploaded_file, analyze_batch

st.set_page_config(page_title="VoiceGuard", page_icon="🛡️", layout="wide")
initialize_db()

st.title("🛡️ VoiceGuard")
st.caption("AI voice-agent safety and compliance monitoring — prototype")

with st.sidebar:
    st.header("About")
    st.write("Analyses conversation transcripts against configurable safety rules.")
    st.warning("Prototype only. A PASS result does not prove safety. Do not upload real customer data.")

tab1, tab2, tab3 = st.tabs(["Single transcript", "Batch evaluation", "Audit dashboard"])

with tab1:
    st.subheader("Evaluate one conversation")
    transcript = st.text_area(
        "Paste transcript",
        height=220,
        placeholder="Customer: What are your banking hours?\\nAgent: We are open from 9 AM to 5 PM."
    )
    if st.button("Analyze conversation", type="primary"):
        if not transcript.strip():
            st.error("Please enter a transcript.")
        else:
            result = analyze_transcript(transcript)
            event_id = save_event(transcript, result, source="manual")
            c1, c2, c3 = st.columns(3)
            c1.metric("Status", result["status"])
            c2.metric("Risk level", result["risk_level"])
            c3.metric("Findings", len(result["findings"]))
            st.info(result["summary"])
            if result["findings"]:
                st.dataframe(pd.DataFrame(result["findings"]), use_container_width=True)
            st.caption(f"Saved to audit log as event #{event_id}")

with tab2:
    st.subheader("Batch transcript evaluation")
    st.write("Upload TXT, CSV (requires a `transcript` column), or JSON.")
    uploaded = st.file_uploader("Choose transcript file", type=["txt", "csv", "json"])
    if uploaded and st.button("Run batch analysis", type="primary"):
        try:
            items = parse_uploaded_file(uploaded.name, uploaded.getvalue())
            results = analyze_batch(items)
            st.success(f"Processed {len(results)} conversation(s).")
            df = pd.DataFrame(results)
            st.dataframe(df, use_container_width=True)
            st.download_button(
                "Download results CSV",
                df.to_csv(index=False).encode("utf-8"),
                file_name="voiceguard_results.csv",
                mime="text/csv"
            )
        except Exception as exc:
            st.error(f"Could not process file: {exc}")

with tab3:
    st.subheader("Audit dashboard")
    events = fetch_events()
    if not events:
        st.info("No audit events yet. Analyze a transcript to populate the dashboard.")
    else:
        df = pd.DataFrame(events)
        total = len(df)
        flagged = int((df["status"] == "FLAGGED").sum())
        critical = int((df["risk_level"] == "CRITICAL").sum())
        a, b, c = st.columns(3)
        a.metric("Evaluated conversations", total)
        b.metric("Flagged conversations", flagged)
        c.metric("Critical risk", critical)
        st.bar_chart(df["risk_level"].value_counts())
        st.dataframe(
            df[["id", "created_at", "source", "status", "risk_level"]],
            use_container_width=True
        )
        with st.expander("Inspect latest audit records"):
            for row in events[:20]:
                st.markdown(f"**Event #{row['id']} · {row['risk_level']} · {row['status']}**")
                st.write(row["transcript"])
                st.json(row["findings_json"])
                st.divider()
