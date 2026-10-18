"""
SnapClass Pipelines Package
Contains AI facial detection/recognition and audio analysis pipelines.
"""
from backend.pipelines.face_pipeline import (
    load_dlib_models,
    get_face_embeddings,
    get_trained_model,
    train_classifier,
    predict_attendance
)
from backend.pipelines.voice_pipeline import (
    load_audio_to_mono_16k,
    preprocess_audio_signal,
    extract_mfcc_embedding,
    get_voice_embedding,
    compute_cosine_similarity,
    identify_speaker,
    process_bulk_audio
)

__all__ = [
    "load_dlib_models",
    "get_face_embeddings",
    "get_trained_model",
    "train_classifier",
    "predict_attendance",
    "load_audio_to_mono_16k",
    "preprocess_audio_signal",
    "extract_mfcc_embedding",
    "get_voice_embedding",
    "compute_cosine_similarity",
    "identify_speaker",
    "process_bulk_audio"
]
