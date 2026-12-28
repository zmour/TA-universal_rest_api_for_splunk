# Universal REST API Add-on for Splunk

**Download:** [TA-universal_rest_api_for_splunk-1.0.0.tgz](https://github.com/zmour/TA-universal_rest_api_for_splunk/releases/latest)

Collects any JSON API by filling in a form: key, password, bearer or OAuth 2, five kinds of paging, and a position that neither loses nor repeats events. No code, no licence key.

- Version: 1.0.0
- Author: Ali Zemour (ali.zemour@gmail.com)
- Works with: Splunk Cloud Platform, Splunk Enterprise 9.x and 10.x, Splunk Enterprise Security
- CIM data models: none (reference data)

## Data collected

| Input | Source type | CIM |
|---|---|---|
| REST API | `rest:json` | - |

## Install

1. Install the add-on on the search heads. On Splunk Enterprise with a distributed setup, install it on the heavy forwarder that runs the inputs and on the indexers too.
2. Splunk Cloud: install it from the app browser, inputs run on the search head (Victoria Experience) or on the IDM (Classic Experience).

## Get access to the source

1. Create an account: address and authentication.
2. Create an input. Example for an API that answers `{"data": [...], "next": "abc"}`:

   | Field | Value |
   |---|---|
   | Endpoint | /v1/events |
   | Records | data |
   | Time field, ID field | created_at, id |
   | Start parameter, format | since, iso |
   | Paging, next page field, page parameter | cursor, next, cursor |

3. **Start parameter** asks only for what is new. Without it, the add-on reads everything at each poll and drops what it already sent.
4. Without a time field, an event has the time of the poll. Without an ID field, the whole record is its identity.
5. Paging: page and offset stop at the first page that is not full. Cursor sends the value of the next page field. Url follows the link found there, on the same host only.
6. Not covered: XML and CSV answers, and next links that come in a header.

## Configure

1. Open the add-on, then **Configuration > Account > Add**. Secrets are encrypted by Splunk.
2. If your Splunk server goes through a proxy, fill in **Configuration > Proxy**. Every call of the add-on uses it.
3. Open **Inputs > Create New Input**, choose the account, the index and the interval.

## Check

```
sourcetype IN ("rest:json") | stats count by sourcetype, event_class
```

Logs of the add-on: `index=_internal source=*ta-universal_rest_api_for_splunk*`. Set the level to DEBUG in **Configuration > Logging** for details.

## How the collection works

- The position is kept in the KV store: a restart neither loses nor repeats events.
- HTTP 429 and 5xx answers are retried up to 5 times, with the delay asked by the service (Retry-After).
- If a poll fails half-way, the next one fills the gap. Delivery is at least once.
- Only https is allowed, and redirects are refused so that a credential never reaches another host.

## Third-party software

requests, urllib3, certifi, idna, charset-normalizer, PySocks, solnlib, splunktaucclib, splunk-sdk, defusedxml, sortedcontainers. Their licenses are in the `lib` folder.

REST API is a trademark of its owner. This add-on is not affiliated with or endorsed by REST API.

## License

Apache-2.0. Bundled libraries keep their own license.

## Release notes 1.0.1

- Fixed: the bundled Python libraries now work with both Python 3.9 and Python 3.13. Version 1.0.0 failed to start on Python 3.9.

## Screenshots

The values are samples.

![Inputs](.github/screenshots/1_inputs.png)

![New input](.github/screenshots/2_new_input.png)

![Account](.github/screenshots/3_account.png)

![New account](.github/screenshots/4_new_account.png)

![Proxy](.github/screenshots/5_proxy.png)
