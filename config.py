"""API configuration for the Lovable demo application."""

BASE_URL = "https://uuroqtuibeghecoicwcc.supabase.co/functions/v1"

SUBMISSIONS_URL = f"{BASE_URL}/submissions"
USERS_URL = f"{BASE_URL}/users"

API_KEY = (
    "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9."
    "eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InV1cm9xdHVpYmVnaGVjb2ljd2NjIiwi"
    "cm9sZSI6ImFub24iLCJpYXQiOjE3NzA0MDU1NjUsImV4cCI6MjA4NTk4MTU2NX0."
    "T3lc1ySQFEAq2_wzSvaN1buToLrIk-_WCyD8qCbUH88"
)

HEADERS = {
    "apikey": API_KEY,
    "Content-Type": "application/json",
}
