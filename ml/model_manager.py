"""Version-checked loading and saving for trusted local model artifacts."""
from __future__ import annotations

from pathlib import Path

import joblib

from ml.preprocessing import PREPROCESS_VERSION

EXPECTED_PREPROCESS_VERSION = PREPROCESS_VERSION


# ---------------------------------------------------------------------------
# Artifact: classifier SVM + parameter whitening CodeBERT
# ---------------------------------------------------------------------------
ARTIFACT_VERSION = 1
MODEL_FILENAME = "codebert_svm.joblib"


def default_model_path():
    return Path(__file__).resolve().parents[1] / "data" / "models" / MODEL_FILENAME


def save_artifact(path, estimator, whitener, metadata, overwrite=False):
    from ml.feature_engineering import FEATURE_NAMES, FEATURE_VERSION

    target = Path(path)
    if target.exists() and not overwrite:
        raise FileExistsError(f"Model sudah ada dan tidak akan ditimpa: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    saved = dict(metadata)
    saved.update({
        "artifact_version": ARTIFACT_VERSION,
        "feature_version": FEATURE_VERSION,
        "pair_feature_names": list(FEATURE_NAMES),
        "preprocessing_version": EXPECTED_PREPROCESS_VERSION,
    })
    bundle = {
        "artifact_version": ARTIFACT_VERSION,
        "estimator": estimator,
        "whitener": whitener.to_dict(),
        "metadata": saved,
    }
    temporary = target.with_suffix(target.suffix + ".tmp")
    try:
        joblib.dump(bundle, temporary, compress=3)
        temporary.replace(target)
    finally:
        if temporary.exists():
            temporary.unlink()
    return target


def load_artifact(path=None):
    """Muat dan validasi artifact model. Kembalikan (estimator, whitener, metadata)."""
    from ml.codebert_encoder import ENCODER_VERSION, MODEL_NAME
    from ml.feature_engineering import FEATURE_NAMES, FEATURE_VERSION
    from ml.semantic_space import EmbeddingWhitener

    target = Path(path) if path else default_model_path()
    if not target.is_file():
        raise FileNotFoundError(
            f"Model belum tersedia: {target}. Latih dengan: python -m ml.train_svm"
        )
    bundle = joblib.load(target)
    if not isinstance(bundle, dict) or bundle.get("artifact_version") != ARTIFACT_VERSION:
        raise ValueError("Artifact bukan model CodeBERT + SVM yang valid.")
    metadata = bundle["metadata"]
    checks = {
        "model_name": MODEL_NAME,
        "encoder_version": ENCODER_VERSION,
        "preprocessing_version": EXPECTED_PREPROCESS_VERSION,
        "feature_version": FEATURE_VERSION,
    }
    for key, expected in checks.items():
        if metadata.get(key) != expected:
            raise ValueError(
                f"Artifact tidak cocok pada {key}: {metadata.get(key)!r} != {expected!r}. "
                "Latih ulang model."
            )
    if tuple(metadata.get("pair_feature_names", ())) != FEATURE_NAMES:
        raise ValueError("Urutan fitur pada artifact tidak cocok dengan engine.")
    whitener = EmbeddingWhitener.from_dict(bundle["whitener"])
    return bundle["estimator"], whitener, metadata
