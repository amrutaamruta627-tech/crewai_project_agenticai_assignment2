import streamlit as st
from pathlib import Path
from crew import run_research
import time

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="CrewAI Research Assistant",
    page_icon="🤖",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
REPORT_PATH = BASE_DIR / "final_report.md"


# -----------------------------------
# APPLICATION HEADER
# -----------------------------------

st.title("🤖 CrewAI Research Assistant")

st.subheader("Researcher | Writer | Reviewer")

st.write(
    "An AI-powered research and report generation system "
    "using CrewAI, Ollama and Streamlit."
)

st.divider()


# -----------------------------------
# RESEARCH INPUT
# -----------------------------------

st.header("Enter Your Research Topic")

with st.form("research_form"):

    topic = st.text_input(
        "Research Topic",
        placeholder="Example: Impact of AI on Education"
    )

    submitted = st.form_submit_button(
        "🚀 Generate Research Report",
        use_container_width=True
    )


# -----------------------------------
# REPORT GENERATION
# -----------------------------------

if submitted:

    if not topic.strip():

        st.warning("Please enter a research topic.")

    else:

        start_time = time.perf_counter()

        try:

            with st.status(
                "🤖 AI agents are processing your research...",
                expanded=True
            ) as status:

                st.write("Connecting to local Ollama model...")

                progress_area = st.empty()
                progress_bar = st.progress(0)

                task_names = [
                    "Researcher",
                    "Writer",
                    "Reviewer"
                ]

                completed_tasks = [0]

                # Callback after each task completes
                def on_task_complete(output):

                    completed_tasks[0] += 1

                    agent_name = task_names[
                        min(completed_tasks[0] - 1, 2)
                    ]

                    progress_area.markdown(
                        f"✅ **{agent_name}** completed its task."
                    )

                    progress_bar.progress(
                        min(completed_tasks[0] / 3, 1.0)
                    )

                st.write(
                    "Starting sequential workflow: "
                    "Researcher → Writer → Reviewer"
                )

                # EXECUTE CREW
                result = run_research(
                    topic.strip(),
                    progress_callback=on_task_complete
                )

                # EXTRACT FINAL OUTPUT
                report = getattr(result, "raw", None)

                if not report:
                    report = str(result)

                report = str(report).strip()

                if not report:
                    raise ValueError(
                        "The agents returned an empty report."
                    )

                # SAVE FINAL REPORT
                REPORT_PATH.write_text(
                    report,
                    encoding="utf-8"
                )

                elapsed = time.perf_counter() - start_time

                # STORE REPORT IN SESSION
                st.session_state["final_report"] = report
                st.session_state["report_topic"] = topic.strip()
                st.session_state["execution_time"] = elapsed

                status.update(
                    label="Research workflow completed!",
                    state="complete",
                    expanded=False
                )

            st.success(
                "Final research report generated and saved successfully!"
            )

        except Exception as error:

            st.error("Report generation failed.")

            with st.expander("View error details"):

                st.exception(error)


# -----------------------------------
# DISPLAY FINAL REPORT
# -----------------------------------

if "final_report" in st.session_state:

    st.divider()

    st.header("📄 Final Reviewed Research Report")

    st.write(
        f"**Topic:** {st.session_state['report_topic']}"
    )

    st.metric(
        "Execution Time",
        f"{st.session_state['execution_time']:.2f} seconds"
    )

    st.markdown(
        st.session_state["final_report"]
    )

    st.divider()


    # -----------------------------------
    # DOWNLOAD REPORT
    # -----------------------------------

    st.download_button(
        label="⬇️ Download Final Report",
        data=st.session_state["final_report"],
        file_name="final_report.md",
        mime="text/markdown",
        use_container_width=True
    )

    st.caption(
        f"Automatically saved at: {REPORT_PATH}"
    )


# -----------------------------------
# FOOTER
# -----------------------------------

st.divider()

st.caption(
    "Built using Python | CrewAI | Ollama | Streamlit"
)