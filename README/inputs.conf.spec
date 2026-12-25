[universal_rest_api_api://<name>]
account = Account to use for this input.
endpoint = Path after the address, for example /v1/events
id_field = 
index = (Default: default)
interval = Time between two polls, in seconds. (Default: 300)
lookback_hours = History collected by the first poll only. (Default: 24)
method = (Default: GET)
next_path = For cursor and url
page_param = 
page_size = (Default: 100)
paging = (Default: none)
params = Sent in the address, or in the body with POST. Example: {"type": "audit"}
records = Path of the list in the answer, for example data.items. Empty: the answer is the list
size_param = 
sourcetype = (Default: rest:json)
start_format = (Default: iso)
start_param = Parameter that takes the start date
time_field = ISO 8601 or epoch
python.required = 3.9, 3.13
* For Python scripts only, selects which Python version to use.
* Set to "3.9" to use the Python 3.9 version.
* Set to "3.13" to use the Python 3.13 version.
* Optional.
* Default: not set
