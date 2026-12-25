import import_declare_test

import sys

from splunklib import modularinput as smi
from helper_universal_rest_api_api import stream_events, validate_input


class UNIVERSAL_REST_API_API(smi.Script):
    def __init__(self):
        super(UNIVERSAL_REST_API_API, self).__init__()

    def get_scheme(self):
        scheme = smi.Scheme('universal_rest_api_api')
        scheme.description = 'REST API'
        scheme.use_external_validation = True
        scheme.streaming_mode_xml = True
        scheme.use_single_instance = False

        scheme.add_argument(
            smi.Argument(
                'name',
                title='Name',
                description='Name',
                required_on_create=True
            )
        )
        scheme.add_argument(
            smi.Argument(
                'account',
                required_on_create=True,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'endpoint',
                required_on_create=True,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'method',
                required_on_create=True,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'params',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'records',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'time_field',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'id_field',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'start_param',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'start_format',
                required_on_create=True,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'paging',
                required_on_create=True,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'next_path',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'page_param',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'size_param',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'page_size',
                required_on_create=False,
            )
        )
        scheme.add_argument(
            smi.Argument(
                'lookback_hours',
                required_on_create=True,
            )
        )
        return scheme

    def validate_input(self, definition: smi.ValidationDefinition):
        return validate_input(definition)

    def stream_events(self, inputs: smi.InputDefinition, ew: smi.EventWriter):
        return stream_events(inputs, ew)


if __name__ == '__main__':
    exit_code = UNIVERSAL_REST_API_API().run(sys.argv)
    sys.exit(exit_code)