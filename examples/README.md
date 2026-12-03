# Examples

Run them from the repository root after `pip install -e ".[signalr]"` (or `pip install "mywebapi-sdk[signalr]"`; examples 02 and 03 need the real-time extra).

| File | What it shows |
|---|---|
| `01_hello.py` | Sign in, list your trade platforms, read the MT4 server time, page through users. |
| `02_realtime_ticks.py` | Live EURUSD ticks from an MT4 trade platform, with automatic reconnect. |
| `03_mt5_deals_and_positions.py` | MT5 deals and position changes as they happen, one line per event. |

All of them target the **staging** environment (`env="staging"`); for production pass `env="production"` and use production credentials. Create the credentials in the Toolbox: staging <https://pre.toolbox.cplugin.com>, production <https://toolbox.cplugin.com>.

## Environment variables

| Variable | Used by | Meaning |
|---|---|---|
| `CPLUGIN_WEBAPI_CLIENT_ID` | all | OAuth2 client id from the Toolbox. |
| `CPLUGIN_WEBAPI_CLIENT_SECRET` | all | OAuth2 client secret from the Toolbox. |
| `CPLUGIN_WEBAPI_TRADE_PLATFORM` | 02, 03 | Id of the trade platform (an MT4 one for 02, an MT5 one for 03). Example 01 prints the ids of your platforms. |

Stop 02 and 03 with Ctrl-C; the connection is closed cleanly. Events that happen while a connection is down are not replayed by the server: after the "reconnected" line, read the current state over REST.
