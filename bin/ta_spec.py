"""API description of this add-on, read by ta_core."""
ADDON = "TA-buildkite_for_splunk"
ROOT = "ta_buildkite_for_splunk"
STREAMS = {'buildkite_audit': {'sourcetype': 'buildkite:audit',
                     'spec': {'url': '{url}/v2/organizations/{organization}/audit_events',
                              'headers': {'Authorization': 'Bearer {api_token}'},
                              'records': 'items',
                              'time': 'occurred_at',
                              'id': 'uuid',
                              'order': 'desc',
                              'page': {'type': 'url',
                                       'path': 'links.next',
                                       'size_param': 'per_page',
                                       'size': 100}}}}
