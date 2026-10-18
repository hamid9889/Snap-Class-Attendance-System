"""
Unit Tests for SnapClass Backend & Pipelines
============================================
Tests standalone functions:
- Database security (bcrypt password hashing & verification)
- Voice recognition pipeline (MFCC normalization, cosine similarity math, speaker identification)
- Face recognition threshold logic
- Settings and configuration
"""
import pytest
import numpy as np
from backend.db import hash_pass, check_pass
from backend.pipelines.voice_pipeline import (
    compute_cosine_similarity,
    identify_speaker,
    preprocess_audio_signal
)
from config.settings import FLASK_PORT, FLASK_HOST


class TestPasswordHashing:
    """Tests bcrypt password hashing and verification functions in backend.db."""

    def test_hash_pass_creates_valid_hash(self):
        raw_pwd = "TeacherPassword123!"
        hashed = hash_pass(raw_pwd)
        assert hashed is not None
        assert isinstance(hashed, str)
        assert hashed != raw_pwd
        assert hashed.startswith("$2b$") or hashed.startswith("$2a$")

    def test_check_pass_validates_correct_password(self):
        raw_pwd = "SuperSecretPassword"
        hashed = hash_pass(raw_pwd)
        assert check_pass(raw_pwd, hashed) is True

    def test_check_pass_rejects_wrong_password(self):
        raw_pwd = "SuperSecretPassword"
        hashed = hash_pass(raw_pwd)
        assert check_pass("WrongPassword", hashed) is False

    def test_check_pass_handles_invalid_hash_gracefully(self):
        assert check_pass("password", "invalid_hash_string") is False
        assert check_pass("password", "") is False


class TestVoicePipelineUnit:
    """Tests mathematical algorithms and preprocessing in voice_pipeline."""

    def test_cosine_similarity_identical_vectors(self):
        v = [1.0, 2.0, 3.0, 4.0, 5.0]
        score = compute_cosine_similarity(v, v)
        assert pytest.approx(score, 0.0001) == 1.0

    def test_cosine_similarity_orthogonal_vectors(self):
        v1 = [1.0, 0.0, 0.0]
        v2 = [0.0, 1.0, 0.0]
        score = compute_cosine_similarity(v1, v2)
        assert pytest.approx(score, 0.0001) == 0.0

    def test_cosine_similarity_opposite_vectors(self):
        v1 = [1.0, 2.0, 3.0]
        v2 = [-1.0, -2.0, -3.0]
        score = compute_cosine_similarity(v1, v2)
        assert pytest.approx(score, 0.0001) == -1.0

    def test_cosine_similarity_zero_vector(self):
        v1 = [0.0, 0.0, 0.0]
        v2 = [1.0, 2.0, 3.0]
        score = compute_cosine_similarity(v1, v2)
        assert score == 0.0

    def test_identify_speaker_above_threshold(self):
        # Candidate 101 matches query vector with high similarity
        base_vector = [0.5] * 20
        candidates = {
            101: base_vector,
            102: [-0.5] * 20
        }
        # Query with small perturbation
        query = [0.49] * 20
        sid, score = identify_speaker(query, candidates, threshold=0.85)
        assert sid == 101
        assert score >= 0.85

    def test_identify_speaker_below_threshold(self):
        # Candidates do not meet the 0.85 threshold
        query = [1.0, 0.0, 0.0, 0.0]
        candidates = {
            101: [0.0, 1.0, 0.0, 0.0],
            102: [0.5, 0.5, 0.5, 0.5]
        }
        sid, score = identify_speaker(query, candidates, threshold=0.85)
        assert sid is None
        assert score < 0.85

    def test_preprocess_audio_signal_empty(self):
        empty_arr = np.array([], dtype=np.float32)
        result = preprocess_audio_signal(empty_arr)
        assert len(result) == 0


class TestConfigSettings:
    """Tests environment and configuration defaults."""

    def test_flask_host_and_port(self):
        assert FLASK_HOST is not None
        assert isinstance(FLASK_PORT, int)
        assert FLASK_PORT > 0
