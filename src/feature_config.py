"""Feature metadata, widget configuration, and input validation helpers."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict, List, Optional, Tuple


@dataclass(frozen=True)
class FeatureSpec:
    """Configuration for a single dataset feature widget and its validation rules."""

    name: str
    label: str
    unit: str
    description: str
    widget_type: str  # "slider", "number", "select"
    min_value: Optional[float] = None
    max_value: Optional[float] = None
    default: Any = 0
    step: Optional[float] = None
    options: Optional[List[Any]] = None
    option_labels: Optional[Dict[Any, str]] = None
    is_int: bool = True


# Known specifications matching heart.csv (UCI Heart Disease dataset)
# Ranges reflect the dataset's actual observed values and documented integer codes.
KNOWN_FEATURE_SPECS: Dict[str, FeatureSpec] = {
    "age": FeatureSpec(
        name="age",
        label="Age (age)",
        unit="years",
        description="Age of the individual in years (dataset range: 29–77).",
        widget_type="slider",
        min_value=29,
        max_value=77,
        default=54,
        step=1,
        is_int=True,
    ),
    "sex": FeatureSpec(
        name="sex",
        label="Sex (sex)",
        unit="code",
        description="Encoded binary attribute in the dataset (0 or 1).",
        widget_type="select",
        options=[0, 1],
        option_labels={0: "0", 1: "1"},
        default=1,
        is_int=True,
    ),
    "cp": FeatureSpec(
        name="cp",
        label="Chest Pain Type (cp)",
        unit="code (0–3)",
        description="Encoded chest pain category in the dataset (0, 1, 2, or 3).",
        widget_type="select",
        options=[0, 1, 2, 3],
        option_labels={0: "0", 1: "1", 2: "2", 3: "3"},
        default=0,
        is_int=True,
    ),
    "trestbps": FeatureSpec(
        name="trestbps",
        label="Resting Blood Pressure (trestbps)",
        unit="mm Hg",
        description="Resting blood pressure in mm Hg (dataset range: 94–200).",
        widget_type="slider",
        min_value=94,
        max_value=200,
        default=130,
        step=1,
        is_int=True,
    ),
    "chol": FeatureSpec(
        name="chol",
        label="Serum Cholesterol (chol)",
        unit="mg/dl",
        description="Serum cholesterol in mg/dl (dataset range: 126–564).",
        widget_type="number",
        min_value=126,
        max_value=564,
        default=240,
        step=1,
        is_int=True,
    ),
    "fbs": FeatureSpec(
        name="fbs",
        label="Fasting Blood Sugar > 120 mg/dl (fbs)",
        unit="code (0–1)",
        description="Binary indicator in the dataset (0 = false, 1 = true).",
        widget_type="select",
        options=[0, 1],
        option_labels={0: "0 (<= 120 mg/dl)", 1: "1 (> 120 mg/dl)"},
        default=0,
        is_int=True,
    ),
    "restecg": FeatureSpec(
        name="restecg",
        label="Resting ECG Results (restecg)",
        unit="code (0–2)",
        description="Encoded resting electrocardiographic result (0, 1, or 2).",
        widget_type="select",
        options=[0, 1, 2],
        option_labels={0: "0", 1: "1", 2: "2"},
        default=1,
        is_int=True,
    ),
    "thalach": FeatureSpec(
        name="thalach",
        label="Max Heart Rate Achieved (thalach)",
        unit="bpm",
        description="Maximum heart rate achieved in bpm (dataset range: 71–202).",
        widget_type="slider",
        min_value=71,
        max_value=202,
        default=150,
        step=1,
        is_int=True,
    ),
    "exang": FeatureSpec(
        name="exang",
        label="Exercise Induced Angina (exang)",
        unit="code (0–1)",
        description="Binary indicator in the dataset (0 or 1).",
        widget_type="select",
        options=[0, 1],
        option_labels={0: "0", 1: "1"},
        default=0,
        is_int=True,
    ),
    "oldpeak": FeatureSpec(
        name="oldpeak",
        label="ST Depression (oldpeak)",
        unit="numeric",
        description="ST depression induced by exercise relative to rest (dataset range: 0.0–6.2).",
        widget_type="number",
        min_value=0.0,
        max_value=6.2,
        default=1.0,
        step=0.1,
        is_int=False,
    ),
    "slope": FeatureSpec(
        name="slope",
        label="Slope of Peak Exercise ST (slope)",
        unit="code (0–2)",
        description="Encoded slope category in the dataset (0, 1, or 2).",
        widget_type="select",
        options=[0, 1, 2],
        option_labels={0: "0", 1: "1", 2: "2"},
        default=1,
        is_int=True,
    ),
    "ca": FeatureSpec(
        name="ca",
        label="Major Vessels Colored (ca)",
        unit="count (0–4)",
        description="Number of major vessels in the dataset (0 to 4).",
        widget_type="select",
        options=[0, 1, 2, 3, 4],
        option_labels={0: "0", 1: "1", 2: "2", 3: "3", 4: "4"},
        default=0,
        is_int=True,
    ),
    "thal": FeatureSpec(
        name="thal",
        label="Thal (thal)",
        unit="code (0–3)",
        description="Encoded thal attribute in the dataset (0, 1, 2, or 3).",
        widget_type="select",
        options=[0, 1, 2, 3],
        option_labels={0: "0", 1: "1", 2: "2", 3: "3"},
        default=2,
        is_int=True,
    ),
}


def get_feature_spec(feature_name: str, numeric_features: List[str]) -> FeatureSpec:
    """Return the FeatureSpec for a metadata feature, with a safe fallback for custom features."""
    if feature_name in KNOWN_FEATURE_SPECS:
        return KNOWN_FEATURE_SPECS[feature_name]

    if feature_name in numeric_features:
        return FeatureSpec(
            name=feature_name,
            label=feature_name,
            unit="numeric",
            description=f"Numeric input for '{feature_name}' from model metadata.",
            widget_type="number",
            min_value=None,
            max_value=None,
            default=0.0,
            step=0.1,
            is_int=False,
        )

    return FeatureSpec(
        name=feature_name,
        label=feature_name,
        unit="category",
        description=f"Categorical input for '{feature_name}' from model metadata.",
        widget_type="text",
        default="",
        is_int=False,
    )


def validate_inputs(
    values: Dict[str, Any],
    feature_names: List[str],
    numeric_features: List[str],
) -> Tuple[bool, List[str]]:
    """Validate user inputs against expected feature names, types, and dataset ranges."""
    errors: List[str] = []

    for fname in feature_names:
        if fname not in values:
            errors.append(f"Missing required feature: '{fname}'.")
            continue

        val = values[fname]
        spec = get_feature_spec(fname, numeric_features)

        if val is None or (isinstance(val, str) and val.strip() == ""):
            errors.append(f"Feature '{fname}' cannot be empty.")
            continue

        if spec.options is not None and val not in spec.options:
            errors.append(f"Feature '{fname}' must be one of {spec.options}, got {val!r}.")
            continue

        if fname in numeric_features or spec.widget_type in {"slider", "number"}:
            try:
                num_val = float(val)
            except (TypeError, ValueError):
                errors.append(f"Feature '{fname}' must be a valid number.")
                continue

            if spec.min_value is not None and num_val < spec.min_value:
                errors.append(
                    f"Feature '{fname}' ({num_val}) is below minimum allowed ({spec.min_value})."
                )
            if spec.max_value is not None and num_val > spec.max_value:
                errors.append(
                    f"Feature '{fname}' ({num_val}) exceeds maximum allowed ({spec.max_value})."
                )

    return (len(errors) == 0, errors)
