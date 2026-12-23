"""Heart Disease Prediction System — Educational Streamlit Web Application."""

from __future__ import annotations

from typing import Any, Dict, List

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.feature_config import get_feature_spec, validate_inputs
from src.model_loader import (
    DEFAULT_METADATA_PATH,
    DEFAULT_MODEL_PATH,
    ModelBundle,
    PredictionResult,
    load_dataset_summary,
    load_model_bundle,
    run_prediction,
)
from src.styles import (
    get_custom_css,
    get_hero_heart_svg,
    render_disclaimer_html,
)


st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(get_custom_css(), unsafe_allow_html=True)


@st.cache_resource(show_spinner=False)
def get_cached_bundle() -> ModelBundle:
    """Load and cache the saved model and metadata from models/."""
    return load_model_bundle(DEFAULT_MODEL_PATH, DEFAULT_METADATA_PATH)


@st.cache_data(show_spinner=False)
def get_cached_dataset() -> pd.DataFrame | None:
    """Load dataset summary from heart.csv or archive (3).zip if available."""
    return load_dataset_summary()


def navigate_to(page_name: str) -> None:
    """Update active page in session state and rerun."""
    st.session_state["active_page"] = page_name
    st.rerun()


def init_session_state() -> None:
    """Initialize required session state keys."""
    if "active_page" not in st.session_state:
        st.session_state["active_page"] = "Home"
    if "last_prediction" not in st.session_state:
        st.session_state["last_prediction"] = None
    if "last_inputs" not in st.session_state:
        st.session_state["last_inputs"] = None
    if "last_metadata" not in st.session_state:
        st.session_state["last_metadata"] = None


def render_top_bar(bundle: ModelBundle) -> None:
    """Render brand header, model status badge, and animated navigation."""
    status_class = "ready" if bundle.is_ready else "missing"
    status_text = (
        "Pipeline Ready (models/heart_disease_model.joblib)"
        if bundle.is_ready
        else "Model Files Not Found"
    )
    status_dot = "●"

    st.markdown(
        f"""
        <div class="brand-header">
            <div class="brand-title">🫀 Heart Disease Prediction System</div>
            <div class="status-pill {status_class}">
                <span>{status_dot}</span>
                <span>{status_text}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    pages = [
        ("Home", "🏠 Home"),
        ("Predict", "🩺 Prediction"),
        ("Results", "📊 Results"),
        ("About", "📘 About"),
    ]
    cols = st.columns(len(pages), gap="small")
    active_page = st.session_state["active_page"]
    for col, (page_key, label) in zip(cols, pages):
        with col:
            btn_type = "primary" if active_page == page_key else "secondary"
            if st.button(label, key=f"nav_{page_key}", type=btn_type, use_container_width=True):
                navigate_to(page_key)

    st.markdown("<div style='height:0.6rem'></div>", unsafe_allow_html=True)


def render_missing_model_notice(bundle: ModelBundle) -> None:
    """Display a clear, actionable notice when model files are missing or invalid."""
    st.warning(
        bundle.error
        or "Model files could not be loaded. Predictions are disabled until valid model artifacts are present."
    )
    st.markdown(
        """
        <div class="glass-card">
            <h4 style="margin-top:0; color:#f8fafc;">Expected Model Artifacts</h4>
            <p style="color:#cbd5e1; margin-bottom:0.6rem;">
                This application strictly uses your saved scikit-learn pipeline and metadata without generating synthetic or random predictions:
            </p>
            <ul style="color:#94a3b8; margin-bottom:0;">
                <li><code>models/heart_disease_model.joblib</code> — Fitted preprocessing + classification pipeline</li>
                <li><code>models/model_metadata.joblib</code> — Dictionary containing <code>feature_names</code>, <code>numeric_features</code>, <code>categorical_features</code>, and <code>target_column</code></li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_home_page(bundle: ModelBundle) -> None:
    """Render the Home page with hero section, animated visual, stats, and workflow."""
    hero_col1, hero_col2 = st.columns([1.65, 1], gap="large")

    with hero_col1:
        st.markdown(
            """
            <div class="hero-card">
                <div class="hero-badge">Educational Machine Learning Project</div>
                <h1 class="hero-title">Heart Disease Prediction</h1>
                <p class="hero-subtitle">
                    An interactive educational dashboard powered by a trained scikit-learn classification
                    pipeline. Explore how tabular clinical dataset features are preprocessed and evaluated
                    to output a dataset class prediction and model probability score.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("<div style='height:0.9rem'></div>", unsafe_allow_html=True)
        cta_col1, cta_col2 = st.columns([1, 1.4])
        with cta_col1:
            if st.button("Start Prediction →", type="primary", use_container_width=True):
                navigate_to("Predict")
        with cta_col2:
            if st.button("Explore Model & Dataset", use_container_width=True):
                navigate_to("About")

    with hero_col2:
        st.markdown(get_hero_heart_svg(), unsafe_allow_html=True)

    st.markdown("<div class='section-heading'>System Overview</div>", unsafe_allow_html=True)

    feature_count = (
        len(bundle.metadata.get("feature_names", []))
        if bundle.is_ready and bundle.metadata
        else 13
    )
    model_type = (
        type(bundle.model.named_steps["model"]).__name__
        if bundle.is_ready and hasattr(bundle.model, "named_steps") and "model" in bundle.model.named_steps
        else ("Loaded Pipeline" if bundle.is_ready else "Awaiting Model")
    )

    s1, s2, s3, s4 = st.columns(4, gap="medium")
    stats = [
        (str(feature_count), "Dataset Features", "Read dynamically from metadata"),
        (model_type, "Active Estimator", "Selected via held-out ROC-AUC"),
        ("5-Fold CV", "Validation Strategy", "Stratified cross-validation"),
        ("Educational", "Intended Scope", "Not a clinical diagnostic tool"),
    ]
    for col, (val, lbl, sub) in zip([s1, s2, s3, s4], stats):
        with col:
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="stat-value">{val}</div>
                    <div class="stat-label">{lbl}</div>
                    <div class="stat-sub">{sub}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("<div class='section-heading'>How the System Works</div>", unsafe_allow_html=True)
    w1, w2, w3 = st.columns(3, gap="medium")
    steps = [
        (
            "01 · Feature Input",
            "Enter dataset attributes using validated sliders, dropdowns, and numeric fields aligned with model_metadata.joblib.",
        ),
        (
            "02 · Pipeline Inference",
            "Your inputs are ordered into a DataFrame matching exact feature names and passed through the saved preprocessing and model pipeline.",
        ),
        (
            "03 · Class & Probability",
            "View the predicted dataset class label and, when supported by the estimator, the predicted class probability.",
        ),
    ]
    for col, (title, desc) in zip([w1, w2, w3], steps):
        with col:
            st.markdown(
                f"""
                <div class="glass-card">
                    <div style="font-weight:700; color:#7dd3fc; font-size:1.05rem; margin-bottom:0.45rem;">{title}</div>
                    <div style="color:#cbd5e1; font-size:0.92rem; line-height:1.55;">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown(render_disclaimer_html(), unsafe_allow_html=True)


def render_prediction_page(bundle: ModelBundle) -> None:
    """Render the Prediction page driven by model_metadata.joblib."""
    st.markdown(
        """
        <div class="glass-card" style="margin-bottom:1.2rem;">
            <h2 style="margin:0 0 0.4rem 0; color:#f8fafc;">Dataset Feature Input</h2>
            <p style="margin:0; color:#cbd5e1; font-size:0.95rem;">
                Enter values matching the dataset's feature names, units, and valid ranges.
                All predictions are computed directly by the loaded machine learning pipeline.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not bundle.is_ready or bundle.metadata is None:
        render_missing_model_notice(bundle)
        st.markdown(render_disclaimer_html(), unsafe_allow_html=True)
        return

    feature_names: List[str] = list(bundle.metadata.get("feature_names", []))
    numeric_features: List[str] = list(bundle.metadata.get("numeric_features", []))

    if not feature_names:
        st.error("`model_metadata.joblib` does not list any `feature_names`.")
        return

    previous_inputs: Dict[str, Any] = st.session_state.get("last_inputs") or {}

    with st.form("prediction_form", clear_on_submit=False):
        input_values: Dict[str, Any] = {}
        cols = st.columns(2, gap="large")

        for idx, fname in enumerate(feature_names):
            spec = get_feature_spec(fname, numeric_features)
            current_default = previous_inputs.get(fname, spec.default)

            with cols[idx % 2]:
                label_text = f"{spec.label} · [{spec.unit}]"
                if spec.widget_type == "slider":
                    if spec.is_int:
                        val = st.slider(
                            label_text,
                            min_value=int(spec.min_value),
                            max_value=int(spec.max_value),
                            value=int(current_default),
                            step=int(spec.step or 1),
                            key=f"input_{fname}",
                        )
                    else:
                        val = st.slider(
                            label_text,
                            min_value=float(spec.min_value),
                            max_value=float(spec.max_value),
                            value=float(current_default),
                            step=float(spec.step or 0.1),
                            key=f"input_{fname}",
                        )
                elif spec.widget_type == "select" and spec.options is not None:
                    default_idx = (
                        spec.options.index(current_default)
                        if current_default in spec.options
                        else 0
                    )
                    val = st.selectbox(
                        label_text,
                        options=spec.options,
                        index=default_idx,
                        format_func=lambda opt, s=spec: (
                            s.option_labels.get(opt, str(opt))
                            if s.option_labels
                            else str(opt)
                        ),
                        key=f"input_{fname}",
                    )
                elif spec.widget_type == "number":
                    kwargs: Dict[str, Any] = {"key": f"input_{fname}"}
                    if spec.is_int:
                        if spec.min_value is not None:
                            kwargs["min_value"] = int(spec.min_value)
                        if spec.max_value is not None:
                            kwargs["max_value"] = int(spec.max_value)
                        kwargs["value"] = int(current_default)
                        kwargs["step"] = int(spec.step or 1)
                    else:
                        if spec.min_value is not None:
                            kwargs["min_value"] = float(spec.min_value)
                        if spec.max_value is not None:
                            kwargs["max_value"] = float(spec.max_value)
                        kwargs["value"] = float(current_default)
                        kwargs["step"] = float(spec.step or 0.1)
                    val = st.number_input(label_text, **kwargs)
                else:
                    val = st.text_input(
                        label_text,
                        value=str(current_default),
                        key=f"input_{fname}",
                    )

                st.markdown(
                    f"<div class='feature-hint'>{spec.description}</div>",
                    unsafe_allow_html=True,
                )
                input_values[fname] = val

        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
        submitted = st.form_submit_button("Predict", use_container_width=True)

    if submitted:
        is_valid, errors = validate_inputs(input_values, feature_names, numeric_features)
        if not is_valid:
            for err in errors:
                st.error(err)
            return

        try:
            result = run_prediction(bundle.model, feature_names, input_values)
        except Exception as exc:
            st.error(f"Prediction failed while executing the saved pipeline: {exc}")
            return

        st.session_state["last_prediction"] = result
        st.session_state["last_inputs"] = input_values
        st.session_state["last_metadata"] = bundle.metadata
        navigate_to("Results")

    st.markdown(render_disclaimer_html(), unsafe_allow_html=True)


def render_probability_chart(result: PredictionResult) -> None:
    """Render an interactive Plotly probability breakdown when predict_proba is available."""
    if not result.class_probabilities:
        return

    labels = [f"Class {k}" for k in result.class_probabilities.keys()]
    values = [round(v * 100, 2) for v in result.class_probabilities.values()]
    colors = ["#38bdf8" if k == str(result.predicted_class) else "#334155" for k in result.class_probabilities.keys()]

    fig = go.Figure(
        data=[
            go.Bar(
                x=labels,
                y=values,
                text=[f"{v:.1f}%" for v in values],
                textposition="auto",
                marker=dict(
                    color=colors,
                    line=dict(color="rgba(125, 211, 252, 0.55)", width=1.5),
                ),
            )
        ]
    )
    fig.update_layout(
        title="Model Class Probability Distribution",
        yaxis=dict(title="Probability (%)", range=[0, 105], gridcolor="rgba(148,163,184,0.14)"),
        xaxis=dict(title="Dataset Target Class"),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15, 31, 61, 0.35)",
        font=dict(color="#e2e8f0", family="Plus Jakarta Sans"),
        height=320,
        margin=dict(l=20, r=20, t=50, b=25),
    )
    st.plotly_chart(fig, use_container_width=True)


def render_results_page() -> None:
    """Render the Results page with model class prediction, probability, and input summary."""
    result: PredictionResult | None = st.session_state.get("last_prediction")
    inputs: Dict[str, Any] | None = st.session_state.get("last_inputs")
    metadata: Dict[str, Any] | None = st.session_state.get("last_metadata")

    if result is None or inputs is None:
        st.markdown(
            """
            <div class="glass-card" style="text-align:center; padding:2.5rem;">
                <h3 style="margin-top:0; color:#f8fafc;">No Prediction Yet</h3>
                <p style="color:#cbd5e1; margin-bottom:1.25rem;">
                    Submit feature values on the Prediction page to view the model's output class and probability.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
        if st.button("Go to Prediction Page →", type="primary", use_container_width=True):
            navigate_to("Predict")
        st.markdown(render_disclaimer_html(), unsafe_allow_html=True)
        return

    pred_str = str(result.predicted_class)
    pill_class = "result-class-1" if pred_str == "1" else "result-class-0"
    prob_html = (
        f"<div class='stat-value'>{result.predicted_probability * 100:.2f}%</div>"
        "<div class='stat-label'>Model Probability for Predicted Class</div>"
        if result.predicted_probability is not None
        else "<div style='color:#94a3b8;'>Probability score is unavailable (estimator does not expose <code>predict_proba</code>).</div>"
    )

    target_col = (metadata or {}).get("target_column", "target")

    c1, c2 = st.columns([1.15, 1], gap="large")
    with c1:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-class-pill {pill_class}">
                    Predicted Dataset Class ({target_col}): {pred_str}
                </div>
                <h2 style="margin:0.25rem 0 0.75rem 0; color:#f8fafc;">Model Inference Result</h2>
                <p style="color:#cbd5e1; line-height:1.6; margin-bottom:1.25rem;">
                    The saved machine learning pipeline classified the submitted feature vector as
                    dataset class <strong>{pred_str}</strong>. This represents a statistical pattern
                    learned from historical dataset labels, not a confirmed medical diagnosis.
                </p>
                {prob_html}
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
        if result.class_probabilities:
            render_probability_chart(result)
        else:
            st.info("Probability chart unavailable for this estimator.")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-heading'>Submitted Input Summary</div>", unsafe_allow_html=True)
    numeric_features = (metadata or {}).get("numeric_features", [])
    summary_rows = []
    for fname, val in inputs.items():
        spec = get_feature_spec(fname, numeric_features)
        summary_rows.append(
            {
                "Feature": fname,
                "Label": spec.label,
                "Value": val,
                "Unit": spec.unit,
            }
        )
    summary_df = pd.DataFrame(summary_rows)
    st.dataframe(summary_df, use_container_width=True, hide_index=True)

    st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
    btn_col1, btn_col2 = st.columns([1, 2])
    with btn_col1:
        if st.button("← Make Another Prediction", type="primary", use_container_width=True):
            navigate_to("Predict")

    st.markdown(render_disclaimer_html(), unsafe_allow_html=True)


def render_about_page(bundle: ModelBundle) -> None:
    """Render the About page detailing objective, algorithms, dataset, metrics, and limitations."""
    st.markdown(
        """
        <div class="glass-card" style="margin-bottom:1.25rem;">
            <h2 style="margin-top:0; color:#f8fafc;">About the Heart Disease Prediction System</h2>
            <p style="color:#cbd5e1; line-height:1.65; margin-bottom:0;">
                This project demonstrates an end-to-end supervised machine learning workflow for tabular
                classification. It connects a trained scikit-learn pipeline exported from
                <code>Heart_Disease_Prediction.ipynb</code> to an interactive Streamlit interface.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    a1, a2 = st.columns(2, gap="large")
    with a1:
        st.markdown(
            """
            <div class="glass-card">
                <h4 style="margin-top:0; color:#7dd3fc;">1. Project Objective</h4>
                <p style="color:#cbd5e1; font-size:0.93rem; line-height:1.6;">
                    Build a reproducible, leak-free classification pipeline on structured tabular heart-disease
                    records, evaluate candidate models on a stratified held-out test set, and serve the
                    selected pipeline through an accessible educational web app.
                </p>
                <h4 style="color:#7dd3fc;">2. Machine Learning Algorithms</h4>
                <ul style="color:#cbd5e1; font-size:0.92rem; line-height:1.6;">
                    <li><strong>Logistic Regression</strong> (<code>max_iter=2000</code>, <code>class_weight="balanced"</code>)</li>
                    <li><strong>Random Forest Classifier</strong> (<code>n_estimators=300</code>, <code>class_weight="balanced"</code>)</li>
                    <li><strong>Gradient Boosting Classifier</strong></li>
                </ul>
                <p style="color:#94a3b8; font-size:0.88rem; margin-bottom:0;">
                    All estimators are wrapped in a <code>ColumnTransformer</code> + <code>Pipeline</code> using
                    median imputation and <code>StandardScaler</code> for numeric features, and most-frequent
                    imputation + <code>OneHotEncoder</code> for categorical features.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with a2:
        st.markdown(
            """
            <div class="glass-card">
                <h4 style="margin-top:0; color:#7dd3fc;">3. Evaluation Metrics</h4>
                <ul style="color:#cbd5e1; font-size:0.92rem; line-height:1.6;">
                    <li><strong>Accuracy, Precision, Recall, F1-Score:</strong> Evaluated on the 20% stratified test split.</li>
                    <li><strong>ROC-AUC:</strong> Primary metric used in the notebook to select the best pipeline.</li>
                    <li><strong>5-Fold Stratified Cross-Validation:</strong> Computed on the training split to assess score stability.</li>
                    <li><strong>Confusion Matrix & Classification Report:</strong> Used to inspect class-level errors.</li>
                </ul>
                <h4 style="color:#7dd3fc;">4. System Limitations</h4>
                <ul style="color:#cbd5e1; font-size:0.92rem; line-height:1.6; margin-bottom:0;">
                    <li>Limited dataset size (302 unique records after deduplicating 1,025 raw rows).</li>
                    <li>Potential sampling bias and historical label quality constraints.</li>
                    <li>No external or prospective clinical validation.</li>
                    <li>Designed strictly for educational demonstration—never for diagnosis or treatment.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    df = get_cached_dataset()
    if df is not None:
        st.markdown("<div class='section-heading'>Dataset Overview (heart.csv)</div>", unsafe_allow_html=True)
        dedup_df = df.drop_duplicates().reset_index(drop=True)
        target_col = (bundle.metadata or {}).get("target_column", "target")
        if target_col not in dedup_df.columns and "target" in dedup_df.columns:
            target_col = "target"

        d1, d2, d3 = st.columns(3, gap="medium")
        with d1:
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="stat-value">{len(df):,}</div>
                    <div class="stat-label">Raw Dataset Rows</div>
                    <div class="stat-sub">Includes {df.duplicated().sum():,} duplicate rows</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with d2:
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="stat-value">{len(dedup_df):,}</div>
                    <div class="stat-label">Unique Records</div>
                    <div class="stat-sub">Used after deduplication</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with d3:
            st.markdown(
                f"""
                <div class="glass-card">
                    <div class="stat-value">{dedup_df.shape[1] - 1}</div>
                    <div class="stat-label">Input Features</div>
                    <div class="stat-sub">Target column: {target_col}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        if target_col in dedup_df.columns:
            counts = dedup_df[target_col].value_counts().sort_index()
            fig = go.Figure(
                data=[
                    go.Bar(
                        x=[f"Class {k}" for k in counts.index],
                        y=counts.values,
                        text=counts.values,
                        textposition="auto",
                        marker_color=["#10b981", "#38bdf8"],
                    )
                ]
            )
            fig.update_layout(
                title=f"Unique Records Target Distribution ({target_col})",
                xaxis_title="Dataset Target Class",
                yaxis_title="Record Count",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(15, 31, 61, 0.35)",
                font=dict(color="#e2e8f0", family="Plus Jakarta Sans"),
                height=320,
                margin=dict(l=20, r=20, t=50, b=25),
            )
            st.plotly_chart(fig, use_container_width=True)

    st.markdown(render_disclaimer_html(), unsafe_allow_html=True)


def main() -> None:
    """Application entrypoint."""
    init_session_state()
    bundle = get_cached_bundle()
    render_top_bar(bundle)

    active_page = st.session_state["active_page"]
    if active_page == "Home":
        render_home_page(bundle)
    elif active_page == "Predict":
        render_prediction_page(bundle)
    elif active_page == "Results":
        render_results_page()
    elif active_page == "About":
        render_about_page(bundle)
    else:
        render_home_page(bundle)


if __name__ == "__main__":
    main()
