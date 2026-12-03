"""Live prices: print every EURUSD tick of an MT4 trade platform until Ctrl-C.

Needs the real-time extra:  pip install "mywebapi-sdk[signalr]"

This script targets the STAGING environment. Set your credentials and the id of
an MT4 trade platform (example 01 lists the ids of your platforms):

    export CPLUGIN_WEBAPI_CLIENT_ID=your-client-id
    export CPLUGIN_WEBAPI_CLIENT_SECRET=your-client-secret
    export CPLUGIN_WEBAPI_TRADE_PLATFORM=your-mt4-trade-platform-id
    python examples/02_realtime_ticks.py

For production, pass env="production" and use production credentials.
Events that happen while the connection is down are not replayed: after
"reconnected" the script would read the current state over REST.
"""
from __future__ import annotations

import os
import threading

from cplugin_webapi_sdk import CPluginWebApiClient


def print_tick(args: list) -> None:
    tick = args[0]
    print(f"{tick['lastTime']}  {tick['symbol']}  bid={tick['bid']}  ask={tick['ask']}")


def main() -> None:
    with CPluginWebApiClient(
        env="staging",
        client_id=os.environ["CPLUGIN_WEBAPI_CLIENT_ID"],
        client_secret=os.environ["CPLUGIN_WEBAPI_CLIENT_SECRET"],
    ) as client:
        rt = client.realtime.mt4(os.environ["CPLUGIN_WEBAPI_TRADE_PLATFORM"])
        rt.on_tick(print_tick)
        rt.on_reconnected(lambda: print("reconnected, subscriptions restored"))

        with rt:  # start() on entry, stop() on exit
            rt.subscribe_to_ticks("EURUSD")
            print("Streaming EURUSD ticks, Ctrl-C to stop.")
            try:
                threading.Event().wait()
            except KeyboardInterrupt:
                print("Stopping.")


if __name__ == "__main__":
    main()
