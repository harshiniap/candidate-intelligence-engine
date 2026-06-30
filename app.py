import os
import tempfile
import pandas as pd
import streamlit as st

from src.pipeline import CandidatePipeline

# ---------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------

st.set_page_config(
    page_title="Candidate Intelligence Engine",
    page_icon="👤",
    layout="wide"
)

# ---------------------------------------------------------
# Header
# ---------------------------------------------------------

st.title("👤 Candidate Intelligence Engine")

st.markdown("""
Merge candidate profiles from **structured** and **unstructured**
sources into a single canonical profile using:

- Validation
- Normalization
- Similarity Matching
- Intelligent Profile Merging
- Configurable Output Projection
""")

st.divider()

# ---------------------------------------------------------
# Sidebar
# ---------------------------------------------------------

st.sidebar.header("Input Files")

csv_file = st.sidebar.file_uploader(
    "Recruiter CSV",
    type=["csv"]
)

notes_file = st.sidebar.file_uploader(
    "Recruiter Notes",
    type=["txt"]
)

projection = st.sidebar.selectbox(
    "Projection Configuration",
    [
        "Default Projection",
        "HR Projection"
    ]
)

if projection == "Default Projection":
    projection_config = "config/projection_config.json"
else:
    projection_config = "config/hr_projection.json"

run_pipeline = st.sidebar.button(
    "🚀 Run Pipeline",
    use_container_width=True
)

# ---------------------------------------------------------
# Main Screen
# ---------------------------------------------------------

st.subheader("Pipeline Overview")

col1, col2, col3 = st.columns(3)

col1.info("📄 Structured Source\n\nRecruiter CSV")

col2.info("📝 Unstructured Source\n\nRecruiter Notes")

col3.info("⚙️ Projection\n\n" + projection)

st.divider()

# ---------------------------------------------------------
# Run Pipeline
# ---------------------------------------------------------

if run_pipeline:

    if csv_file is None or notes_file is None:

        st.error("Please upload both input files.")

    else:

        with tempfile.TemporaryDirectory() as temp_dir:

            csv_path = os.path.join(
                temp_dir,
                csv_file.name
            )

            notes_path = os.path.join(
                temp_dir,
                notes_file.name
            )

            with open(csv_path, "wb") as file:
                file.write(csv_file.getbuffer())

            with open(notes_path, "wb") as file:
                file.write(notes_file.getbuffer())

            status = st.status(
                "Running Candidate Intelligence Pipeline...",
                expanded=True
            )

            status.write("📥 Loading candidate data...")
            status.write("✅ Validating records...")
            status.write("🔄 Normalizing profiles...")
            status.write("🔍 Matching duplicate candidates...")
            status.write("🤝 Merging candidate profiles...")
            status.write("📦 Applying projection configuration...")
            status.write("💾 Exporting JSON and CSV...")

            pipeline = CandidatePipeline(
                csv_path=csv_path,
                notes_path=notes_path,
                projection_config=projection_config
            )

            profiles = pipeline.run()

            status.update(
                label="Pipeline completed successfully!",
                state="complete"
            )

        st.success("Pipeline executed successfully.")

        # -------------------------------------------------

        st.subheader("Execution Summary")

        metric1, metric2, metric3 = st.columns(3)

        metric1.metric(
            "Merged Profiles",
            len(profiles)
        )

        metric2.metric(
            "Projection",
            projection.replace(" Projection", "")
        )

        metric3.metric(
            "Output",
            "JSON + CSV"
        )

        st.divider()

        # -------------------------------------------------

        st.subheader("Merged Candidate Profiles")

        df = pd.DataFrame(profiles)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        # -------------------------------------------------

        st.subheader("JSON Preview")

        st.json(profiles)

        st.divider()

        # -------------------------------------------------

        download1, download2 = st.columns(2)

        with download1:

            with open(
                "data/output/merged_profiles.json",
                "rb"
            ) as file:

                st.download_button(
                    "⬇ Download JSON",
                    file,
                    file_name="merged_profiles.json",
                    mime="application/json",
                    use_container_width=True
                )

        with download2:

            with open(
                "data/output/merged_profiles.csv",
                "rb"
            ) as file:

                st.download_button(
                    "⬇ Download CSV",
                    file,
                    file_name="merged_profiles.csv",
                    mime="text/csv",
                    use_container_width=True
                )

# ---------------------------------------------------------
# Footer
# ---------------------------------------------------------

st.divider()

st.caption(
    "Candidate Intelligence Engine • Eightfold AI Assessment • Python + Streamlit"
)