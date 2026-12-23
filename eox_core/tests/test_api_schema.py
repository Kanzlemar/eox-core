import pytest
from django.test import override_settings

# Import the generator after patching
from eox_core.api_schema import APISchemaGenerator

# Ensure the generator can be instantiated and the method returns a dict
@override_settings(LMS_ROOT_URL='https://example.com')
@pytest.mark.django_db
def test_get_security_definitions_returns_dict():
    """The API schema generator should return a plain dict for security
    definitions without raising an exception.
    """
    generator = APISchemaGenerator()
    security = generator.get_security_definitions()
    assert isinstance(security, dict), "Security definitions should be a dict"
    assert 'OAuth2' in security, "OAuth2 definition missing"
    oauth = security['OAuth2']
    assert oauth['type'] == 'oauth2', "Incorrect OAuth2 type"
    assert oauth['flow'] == 'application', "Incorrect OAuth2 flow"
    assert oauth['tokenUrl'] == 'https://example.com/oauth2/access_token/'
