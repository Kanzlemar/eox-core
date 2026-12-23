"""
Swagger view generator
"""
from django.conf import settings
from django.urls import re_path
from drf_yasg.generators import OpenAPISchemaGenerator
from drf_yasg.openapi import SwaggerDict
from drf_yasg.views import get_schema_view
from edx_api_doc_tools import get_docs_cache_timeout, make_api_info
from rest_framework import permissions

from eox_core.api.v1 import views


class APISchemaGenerator(OpenAPISchemaGenerator):
    """
    Schema generator for eox-core.

    Define an exclusive base path to perform requests for each endpoint and a
    specific security definition using oauth without overwritting project wide
    settings.
    """

    def get_schema(self, request=None, public=False):
        schema = super().get_schema(request, public)
        schema.base_path = '/eox-core/api/v1/'
        return schema

        def get_security_definitions(self):
        """Return security definitions for the API schema.

        The original implementation used ``SwaggerDict.as_odict`` which
        was deprecated in drf-yasg 1.21.15 and raised an ``AttributeError``
        when a plain ``dict`` was passed.  Returning the plain dictionary
        works with all supported drf-yasg versions and keeps the behaviour
        identical for older releases.
        """
        security_definitions = {
            'OAuth2': {
                'flow': 'application',
                'tokenUrl': f'{settings.LMS_ROOT_URL}/oauth2/access_token/',
                'type': 'oauth2',
            },
        }
        # ``SwaggerDict.as_odict`` is deprecated and fails on plain dicts.
        # Returning the dict directly is compatible with all drf-yasg
        # versions and preserves the expected output.
        return security_definitions
            def get_security_definitions(self):
                security_definitions = {
                    'OAuth2': {
                        'flow': 'application',
                        'tokenUrl': f'{settings.LMS_ROOT_URL}/oauth2/access_token/',
                        'type': 'oauth2',
                    },
                }
                return security_definitions


api_urls = [  # pylint: disable=invalid-name
    re_path(r'^enrollment/$', views.EdxappEnrollment.as_view(), name='edxapp-enrollment'),
    re_path(r'^grade/$', views.EdxappGrade.as_view(), name='edxapp-grade'),
    re_path(r'^user/$', views.EdxappUser.as_view(), name='edxapp-user'),
]

if getattr(settings, "EOX_CORE_ENABLE_UPDATE_USERS", None):
    api_urls += [
        re_path(r'^update-user/$', views.EdxappUserUpdater.as_view(), name='edxapp-user-updater'),
    ]

api_info = make_api_info(  # pylint: disable=invalid-name
    title="eox core",
    version="v1",
    email=" contact@edunext.co",
    description="REST APIs to interact with edxapp",
)

docs_ui_view = get_schema_view(  # pylint: disable=invalid-name
    api_info,
    generator_class=APISchemaGenerator,
    public=True,
    permission_classes=(permissions.AllowAny,),
    patterns=api_urls,
).with_ui('swagger', cache_timeout=get_docs_cache_timeout())
