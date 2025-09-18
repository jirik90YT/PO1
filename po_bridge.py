# Bridge pro PocketOption knihovnu (zatím mock)
# Tady bys importoval knihovnu z po-lib a používal ji pro přístup k datům
# from po_lib.pocketoptionapi_async.client import PocketOptionClient

async def get_po_chart():
    # Tady bude reálná komunikace s PocketOption API
    # Pro teď jen vracíme mock
    return {
        "pair": "EUR/USD",
        "candles": [
            {"time": "2025-09-18T12:00:00Z", "open": 1.084, "close": 1.085},
            {"time": "2025-09-18T12:01:00Z", "open": 1.085, "close": 1.086},
        ],
    }
