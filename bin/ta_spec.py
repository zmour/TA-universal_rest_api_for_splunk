"""API description of this add-on, read by ta_core."""
ADDON = "TA-universal_rest_api_for_splunk"
ROOT = "ta_universal_rest_api_for_splunk"
STREAMS = {'universal_rest_api_api': {'sourcetype': 'rest:json',
                            'spec': {'handler': 'rest', 'url': '{url}', 'time': 'time'}}}
