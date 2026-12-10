"""One-time GA4 OAuth setup. Opens a browser for consent, saves the token.

Run once:  python ga4_auth.py
Token saved to ~/.config/local-seo-audit/ga4-tokens.json (analytics.readonly scope).
Other scripts reuse it via get_ga4_creds().
"""
import json, os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

# Point GA4_CLIENT_SECRET at the OAuth client JSON you download from Google Cloud
# (APIs & Services -> Credentials -> OAuth client -> Desktop app). Default location below.
CLIENT_SECRET = os.path.expanduser(os.getenv("GA4_CLIENT_SECRET", "~/.config/local-seo-audit/ga4-client-secret.json"))
TOKEN = os.path.expanduser(os.getenv("GA4_TOKENS", "~/.config/local-seo-audit/ga4-tokens.json"))
SCOPES = ["https://www.googleapis.com/auth/analytics.readonly"]


def get_ga4_creds():
    creds = None
    if os.path.exists(TOKEN):
        creds = Credentials.from_authorized_user_file(TOKEN, SCOPES)
    if not creds or not creds.valid:
        from google.auth.transport.requests import Request
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            from google_auth_oauthlib.flow import InstalledAppFlow
            flow = InstalledAppFlow.from_client_secrets_file(CLIENT_SECRET, SCOPES)
            creds = flow.run_local_server(port=0, prompt="consent",
                                          authorization_prompt_message="Opening browser to authorize GA4 access...")
        os.makedirs(os.path.dirname(TOKEN), exist_ok=True)
        open(TOKEN, "w").write(creds.to_json())
    return creds


if __name__ == "__main__":
    creds = get_ga4_creds()
    # list GA4 properties the account can see
    admin = build("analyticsadmin", "v1beta", credentials=creds, cache_discovery=False)
    accts = admin.accountSummaries().list().execute().get("accountSummaries", [])
    print("Authorized. GA4 properties you can access:")
    for a in accts:
        for p in a.get("propertySummaries", []):
            print(f"  {p.get('property')}  |  {p.get('displayName')}")
