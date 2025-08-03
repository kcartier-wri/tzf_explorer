
from timezonefinder import TimezoneFinder

def get_tzname(latitude: float, longitude: float) -> str:
    tf = TimezoneFinder()
    tz_name = tf.timezone_at(lat=latitude, lng=longitude)
    return tz_name or "Unknown"
