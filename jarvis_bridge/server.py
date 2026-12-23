import json
import os
import time
import urllib.request
import urllib.error
from intelligence import JarvisIntelligence
from memory import initialize, save_observations
HA_URL = "http://supervisor/core/api"
TOKEN = os.environ.get("SUPERVISOR_TOKEN", "")

def get_entities():
    if not TOKEN:
        raise RuntimeError("Supervisor token unavailable")

    request = urllib.request.Request(
        f"{HA_URL}/states",
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
        },
    )

    with urllib.request.urlopen(request, timeout=15) as response:
        return json.load(response)
intelligence = JarvisIntelligence()
initialize()
print("JARVIS Bridge v0.1.0 starting", flush=True)

while True:
    try:
        entities = get_entities()
        domains = {}
        analysis = intelligence.analyze(entities)
        if analysis["observations"]:
            save_observations (analysis["observations"])
        if analysis["changes_detected"] > 0:
           print(
               f"JARVIS INTELLIGENCE | "
               f"{analysis['changes_detected']} changes detected",
               flush=True,
           )
        for entity in entities:
            domain = entity["entity_id"].split(".")[0]
            domains[domain] = domains.get(domain, 0) + 1

        print(
            f"JARVIS ONLINE | "
            f"{len(entities)} entities | "
            f"{len(domains)} domains",
            flush=True,
        )

    except Exception as error:
        print(
            f"JARVIS connection error: {error}",
            flush=True,
        )

    time.sleep(300)
