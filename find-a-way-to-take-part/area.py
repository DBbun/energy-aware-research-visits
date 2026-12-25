"""Sites that are recruiting within 10 miles of downtown Boston (point 42.3555, -71.0605)."""
import math
def miles(a, b):
    r = math.radians
    d = math.sin(r(a - 42.3555) / 2) ** 2 + math.cos(r(a)) * math.cos(r(42.3555)) * math.sin(r(b + 71.0605) / 2) ** 2
    return 3958.8 * 2 * math.asin(math.sqrt(d))
def near(s):
    return [l for l in s["protocolSection"].get("contactsLocationsModule", {}).get("locations", [])
            if "geoPoint" in l and l.get("status") == "RECRUITING" and miles(l["geoPoint"]["lat"], l["geoPoint"]["lon"]) <= 10]
