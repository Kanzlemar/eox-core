import pytest
from django.test import override_settings
from eox_core.api_schema import APISchemaGenerator

# The test ensures that the security definitions are returned as a plain
# dictionary and contain the expected OAuth2 key.  It also verifies that
# the generator does not raise an exception when drf-yasg >= 1.21.15 is
# used.

@pytest.mark.django_db
@override_settings(LMS_ROOT_URL="https://example.com")
def test_get_security_definitions_returns_dict():
    generator = APISchemaGenerator()
    security_definitions = generator.get_security_definitions()
    assert isinstance(security_definitions, dict)
    assert "OAuth2" in security_definitions
    oauth = security_definitions["OAuth2"]
    assert oauth["type"] == "oauth2"
    assert oauth["flow"] == "application"
    assert oauth["tokenUrl"] == "https://example.com/oauth2/access_token/"

# A minimal test for the base_path modification in ``get_schema``.
@override_settings(LMS_ROOT_URL="https://example.com")
def test_get_schema_base_path():
    generator = APISchemaGenerator()
    schema = generator.get_schema(request=None, public=True)
    assert schema.base_path == "/eox-core/api/v1/"
