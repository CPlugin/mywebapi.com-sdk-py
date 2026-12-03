"""MT5 deals and positions as they happen: one line per event until Ctrl-C.

This is the "CRM without polling" scenario: the trade server pushes every deal
and every position change, so the back office never has to poll.

Needs the real-time extra:  pip install "mywebapi-sdk[signalr]"

This script targets the STAGING environment. Set your credentials and the id of
an MT5 trade platform (example 01 lists the ids of your platforms):

    export CPLUGIN_WEBAPI_CLIENT_ID=your-client-id
    export CPLUGIN_WEBAPI_CLIENT_SECRET=your-client-secret
    export CPLUGIN_WEBAPI_TRADE_PLATFORM=your-mt5-trade-platform-id
    python examples/03_mt5_deals_and_positions.py

For production, pass env="production" and use production credentials.
Events that happen while the connection is down are not replayed: re-read the
open positions over REST when "reconnected" is printed.
"""
from __future__ import annotations

import os
import threading

from cplugin_webapi_sdk import CPluginWebApiClient


def print_deal(args: list) -> None:
    d = args[0]
    print(f"DEAL     {d['kind'].value:<8} #{d['deal']} login={d['login']} {d['symbol']} "
          f"{d['action']} volume={d['volume']} price={d['price']} profit={d['profit']}")


def print_position(args: list) -> None:
    p = args[0]
    print(f"POSITION {p['kind'].value:<8} #{p['position']} login={p['login']} {p['symbol']} "
          f"{p['action']} volume={p['volume']} open={p['priceOpen']} profit={p['profit']}")


def main() -> None:
    with CPluginWebApiClient(
        env="staging",
        client_id=os.environ["CPLUGIN_WEBAPI_CLIENT_ID"],
        client_secret=os.environ["CPLUGIN_WEBAPI_CLIENT_SECRET"],
    ) as client:
        rt = client.realtime.mt5(os.environ["CPLUGIN_WEBAPI_TRADE_PLATFORM"])
        rt.on_deal(print_deal)
        rt.on_position(print_position)
        rt.on_reconnected(lambda: print("reconnected: re-read the open positions over REST"))

        with rt:  # start() on entry, stop() on exit
            rt.subscribe_to_deals()
            rt.subscribe_to_positions()
            print("Waiting for deals and positions, Ctrl-C to stop.")
            try:
                threading.Event().wait()
            except KeyboardInterrupt:
                print("Stopping.")


if __name__ == "__main__":
    main()
