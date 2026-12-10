"""Shared Google Search Console auth helper.

Builds a Search Console API client from the OAuth credentials (see SETUP.md)
(refresh-token flow). Override paths with env vars GSC_TOKENS / GSC_CLIENT_SECRET.
"""
import json
import os
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

DEFAULT_TOKENS = os.path.expanduser("~/.config/local-seo-audit/gsc-tokens.json")
DEFAULT_SECRET = os.path.expanduser("~/.config/local-seo-audit/gsc-client-secret.json")
SCOPE = "https://www.googleapis.com/auth/webmasters.readonly"


def get_service():
    tok_path = os.getenv("GSC_TOKENS", DEFAULT_TOKENS)
    sec_path = os.getenv("GSC_CLIENT_SECRET", DEFAULT_SECRET)
    t = json.load(open(tok_path))
    s = json.load(open(sec_path))["installed"]
    creds = Credentials(
        token=t.get("access_token"),
        refresh_token=t["refresh_token"],
        token_uri=s.get("token_uri", "https://oauth2.googleapis.com/token"),
        client_id=s["client_id"],
        client_secret=s["client_secret"],
        scopes=[t.get("scope", SCOPE)],
    )
    return build("searchconsole", "v1", credentials=creds, cache_discovery=False)


def list_properties():
    svc = get_service()
    return [(e["siteUrl"], e["permissionLevel"]) for e in svc.sites().list().execute().get("siteEntry", [])]
