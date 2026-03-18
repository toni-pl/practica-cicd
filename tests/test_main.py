"""Tests for FastAPI endpoints."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


class TestHealthEndpoint:
    """Test suite for health check endpoint."""

    def test_health_check_status_code(self):
        """Test health endpoint returns 200."""
        response = client.get("/health")
        assert response.status_code == 200

    def test_health_check_response_structure(self):
        """Test health endpoint returns correct structure."""
        response = client.get("/health")
        data = response.json()
        assert "status" in data
        assert "version" in data

    def test_health_check_status_value(self):
        """Test health endpoint returns ok status."""
        response = client.get("/health")
        data = response.json()
        assert data["status"] == "ok"

    def test_health_check_version(self):
        """Test health endpoint returns version."""
        response = client.get("/health")
        data = response.json()
        assert data["version"] == "1.0.0"


class TestRootEndpoint:
    """Test suite for root endpoint."""

    def test_root_status_code(self):
        """Test root endpoint returns 200."""
        response = client.get("/")
        assert response.status_code == 200

    def test_root_response_structure(self):
        """Test root endpoint returns message."""
        response = client.get("/")
        data = response.json()
        assert "message" in data

    def test_root_response_content(self):
        """Test root endpoint returns welcome message."""
        response = client.get("/")
        data = response.json()
        assert "Bienvenido" in data["message"]


class TestAddEndpoint:
    """Test suite for add endpoint."""

    def test_add_status_code(self):
        """Test add endpoint returns 200."""
        response = client.post("/add", json={"a": 2, "b": 3})
        assert response.status_code == 200

    def test_add_correct_result(self):
        """Test add endpoint returns correct result."""
        response = client.post("/add", json={"a": 2, "b": 3})
        data = response.json()
        assert data["result"] == 5

    def test_add_response_structure(self):
        """Test add endpoint response structure."""
        response = client.post("/add", json={"a": 2, "b": 3})
        data = response.json()
        assert "operation" in data
        assert "a" in data
        assert "b" in data
        assert "result" in data

    def test_add_negative_numbers(self):
        """Test add endpoint with negative numbers."""
        response = client.post("/add", json={"a": -5, "b": 3})
        data = response.json()
        assert data["result"] == -2

    def test_add_decimals(self):
        """Test add endpoint with decimals."""
        response = client.post("/add", json={"a": 1.5, "b": 2.5})
        data = response.json()
        assert data["result"] == 4.0


class TestSubtractEndpoint:
    """Test suite for subtract endpoint."""

    def test_subtract_status_code(self):
        """Test subtract endpoint returns 200."""
        response = client.post("/subtract", json={"a": 5, "b": 3})
        assert response.status_code == 200

    def test_subtract_correct_result(self):
        """Test subtract endpoint returns correct result."""
        response = client.post("/subtract", json={"a": 5, "b": 3})
        data = response.json()
        assert data["result"] == 2

    def test_subtract_response_structure(self):
        """Test subtract endpoint response structure."""
        response = client.post("/subtract", json={"a": 5, "b": 3})
        data = response.json()
        assert data["operation"] == "subtract"
        assert data["a"] == 5
        assert data["b"] == 3


class TestMultiplyEndpoint:
    """Test suite for multiply endpoint."""

    def test_multiply_status_code(self):
        """Test multiply endpoint returns 200."""
        response = client.post("/multiply", json={"a": 4, "b": 5})
        assert response.status_code == 200

    def test_multiply_correct_result(self):
        """Test multiply endpoint returns correct result."""
        response = client.post("/multiply", json={"a": 4, "b": 5})
        data = response.json()
        assert data["result"] == 20

    def test_multiply_by_zero(self):
        """Test multiply endpoint by zero."""
        response = client.post("/multiply", json={"a": 5, "b": 0})
        data = response.json()
        assert data["result"] == 0


class TestDivideEndpoint:
    """Test suite for divide endpoint."""

    def test_divide_status_code(self):
        """Test divide endpoint returns 200."""
        response = client.post("/divide", json={"a": 10, "b": 2})
        assert response.status_code == 200

    def test_divide_correct_result(self):
        """Test divide endpoint returns correct result."""
        response = client.post("/divide", json={"a": 10, "b": 2})
        data = response.json()
        assert data["result"] == 5

    def test_divide_by_zero(self):
        """Test divide endpoint by zero returns error."""
        response = client.post("/divide", json={"a": 10, "b": 0})
        assert response.status_code == 400
        data = response.json()
        assert "detail" in data
        assert "Cannot divide by zero" in data["detail"]

    def test_divide_response_structure(self):
        """Test divide endpoint response structure."""
        response = client.post("/divide", json={"a": 10, "b": 2})
        data = response.json()
        assert data["operation"] == "divide"
        assert data["a"] == 10
        assert data["b"] == 2

    def test_divide_result_decimal(self):
        """Test divide endpoint with decimal result."""
        response = client.post("/divide", json={"a": 1, "b": 2})
        data = response.json()
        assert data["result"] == 0.5
