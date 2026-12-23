"""Model and metadata loading plus prediction execution using joblib."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional
import zipfile

import joblib
import numpy as np
import pandas as pd


DEFAULT_MODEL_PATH = Path("models") / "heart_disease_model.joblib"
DEFAULT_METADATA_PATH = Path("models") / "model_metadata.joblib"
DEFAULT_ARCHIVE_PATH = Path("archive (3).zip")


@dataclass
class ModelBundle:
    """Container for the loaded model pipeline, metadata, and any load error."""

    model: Optional[Any]
    metadata: Optional[Dict[str, Any]]
    error: Optional[str] = None

    @property
    def is_ready(self) -> bool:
        return self.model is not None and self.metadata is not None and self.error is None


@dataclass
class PredictionResult:
    """Structured output returned from the actual trained scikit-learn pipeline."""

    predicted_class: Any
    predicted_probability: Optional[float]
    class_probabilities: Optional[Dict[str, float]]
    classes: Optional[List[Any]]


def load_model_bundle(
    model_path: Path = DEFAULT_MODEL_PATH,
    metadata_path: Path = DEFAULT_METADATA_PATH,
) -> ModelBundle:
    """Load the saved model pipeline and metadata without fabricating anything."""
    missing: List[str] = []
    if not model_path.exists():
        missing.append(str(model_path))
    if not metadata_path.exists():
        missing.append(str(metadata_path))

    if missing:
        return ModelBundle(
            model=None,
            metadata=None,
            error=(
                "Required model artifact(s) not found: "
                + ", ".join(missing)
                + ". Place your trained model files in the `models/` directory "
                + "or run `Heart_Disease_Prediction.ipynb` to export them."
            ),
        )

    try:
        model = joblib.load(model_path)
    except Exception as exc:  # pragma: no cover - defensive file load guard
        return ModelBundle(
            model=None,
            metadata=None,
            error=f"Failed to load model from '{model_path}': {exc}",
        )

    try:
        metadata = joblib.load(metadata_path)
    except Exception as exc:  # pragma: no cover - defensive file load guard
        return ModelBundle(
            model=None,
            metadata=None,
            error=f"Failed to load metadata from '{metadata_path}': {exc}",
        )

    if not isinstance(metadata, dict) or "feature_names" not in metadata:
        return ModelBundle(
            model=None,
            metadata=None,
            error=(
                f"Invalid metadata format in '{metadata_path}'. "
                "Expected a dictionary containing 'feature_names'."
            ),
        )

    return ModelBundle(model=model, metadata=metadata, error=None)


def run_prediction(
    model: Any,
    feature_names: List[str],
    input_values: Dict[str, Any],
) -> PredictionResult:
    """Execute prediction strictly through the loaded model pipeline."""
    ordered_row = {fname: input_values[fname] for fname in feature_names}
    input_df = pd.DataFrame([ordered_row], columns=feature_names)

    raw_pred = model.predict(input_df)
    predicted_class = raw_pred[0]
    if isinstance(predicted_class, np.generic):
        predicted_class = predicted_class.item()

    predicted_probability: Optional[float] = None
    class_probabilities: Optional[Dict[str, float]] = None
    classes_list: Optional[List[Any]] = None

    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(input_df)[0]
        raw_classes = getattr(model, "classes_", list(range(len(probs))))
        classes_list = [
            c.item() if isinstance(c, np.generic) else c for c in raw_classes
        ]
        class_probabilities = {
            str(cls_val): float(prob_val)
            for cls_val, prob_val in zip(classes_list, probs)
        }
        if predicted_class in classes_list:
            idx = classes_list.index(predicted_class)
            predicted_probability = float(probs[idx])
        else:
            predicted_probability = float(np.max(probs))

    return PredictionResult(
        predicted_class=predicted_class,
        predicted_probability=predicted_probability,
        class_probabilities=class_probabilities,
        classes=classes_list,
    )


def load_dataset_summary(archive_path: Path = DEFAULT_ARCHIVE_PATH) -> Optional[pd.DataFrame]:
    """Read heart.csv from archive (3).zip in memory for educational statistics on About page."""
    if Path("heart.csv").exists():
        try:
            return pd.read_csv("heart.csv")
        except Exception:
            return None

    if archive_path.exists():
        try:
            with zipfile.ZipFile(archive_path, "r") as zf:
                if "heart.csv" in zf.namelist():
                    with zf.open("heart.csv") as f:
                        return pd.read_csv(f)
        except Exception:
            return None
    return None
