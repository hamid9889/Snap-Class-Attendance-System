"""
Integration Tests for SnapClass REST API
========================================
Tests HTTP endpoints via Flask test client:
- Health check (/api/health)
- Static files (/css/style.css, /js/app.js, /js/charts.js)
- Teacher authentication validations (/api/teacher/login, /api/teacher/register)
- Student FaceID validations (/api/student/login-face, /api/student/register)
- Attendance scanner validations (/api/attendance/face-scan, /api/attendance/voice-scan)
- QR code generator endpoint (/api/subject/<code_id>/qr)
"""
import pytest
import json


class TestHealthEndpoint:
    """Tests the /api/health monitoring route."""

    def test_health_check_returns_200(self, client):
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.get_json()
        assert data["status"] == "healthy"
        assert "SnapClass" in data["service"]
        assert "timestamp" in data


class TestStaticRoutes:
    """Tests that frontend static assets are properly served."""

    def test_index_route(self, client):
        response = client.get("/")
        assert response.status_code == 200
        assert b"SNAPCLASS" in response.data

    def test_css_route(self, client):
        response = client.get("/css/style.css")
        assert response.status_code == 200
        assert b"--primary" in response.data

    def test_js_app_route(self, client):
        response = client.get("/js/app.js")
        assert response.status_code == 200
        assert b"getApiUrl" in response.data

    def test_js_charts_route(self, client):
        response = client.get("/js/charts.js")
        assert response.status_code == 200
        assert b"renderAnalyticsCharts" in response.data

    def test_background_image_route(self, client):
        response = client.get("/css/background.png")
        assert response.status_code == 200
        assert "image/png" in response.content_type


class TestTeacherAuthValidation:
    """Tests validation and error handling on teacher routes."""

    def test_teacher_login_empty_payload(self, client):
        response = client.post(
            "/api/teacher/login",
            data=json.dumps({}),
            content_type="application/json"
        )
        assert response.status_code == 400
        data = response.get_json()
        assert data["success"] is False
        assert "required" in data["error"].lower()

    def test_teacher_register_missing_fields(self, client):
        response = client.post(
            "/api/teacher/register",
            data=json.dumps({"username": "hamid"}),
            content_type="application/json"
        )
        assert response.status_code == 400
        data = response.get_json()
        assert data["success"] is False

    def test_teacher_register_password_mismatch(self, client):
        response = client.post(
            "/api/teacher/register",
            data=json.dumps({
                "username": "newteacher",
                "name": "New Teacher",
                "password": "Password123",
                "confirm_password": "DifferentPassword123"
            }),
            content_type="application/json"
        )
        assert response.status_code == 400
        data = response.get_json()
        assert data["success"] is False
        assert "match" in data["error"].lower()


class TestStudentAuthValidation:
    """Tests validation and error handling on student routes."""

    def test_student_face_login_no_image(self, client):
        response = client.post(
            "/api/student/login-face",
            data=json.dumps({}),
            content_type="application/json"
        )
        assert response.status_code == 400
        data = response.get_json()
        assert data["success"] is False

    def test_student_register_missing_name(self, client):
        response = client.post(
            "/api/student/register",
            data=json.dumps({"image": "base64data"}),
            content_type="application/json"
        )
        assert response.status_code == 400
        data = response.get_json()
        assert data["success"] is False


class TestAttendanceScanValidation:
    """Tests request validation on AI attendance scanning endpoints."""

    def test_face_scan_missing_subject_id(self, client):
        response = client.post(
            "/api/attendance/face-scan",
            data=json.dumps({"images": []}),
            content_type="application/json"
        )
        assert response.status_code == 400

    def test_voice_scan_missing_subject_id(self, client):
        response = client.post(
            "/api/attendance/voice-scan",
            data={},
            content_type="multipart/form-data"
        )
        assert response.status_code == 400

    def test_confirm_attendance_empty_logs(self, client):
        response = client.post(
            "/api/attendance/confirm",
            data=json.dumps({"logs": []}),
            content_type="application/json"
        )
        assert response.status_code == 400


class TestQrCodeGeneration:
    """Tests dynamic course enrollment QR code generation."""

    def test_qr_code_returns_png_bytes(self, client):
        response = client.get("/api/subject/CS101/qr")
        assert response.status_code == 200
        assert response.mimetype == "image/png"
        # Check standard PNG header magic bytes
        assert response.data.startswith(b"\x89PNG\r\n\x1a\n")
