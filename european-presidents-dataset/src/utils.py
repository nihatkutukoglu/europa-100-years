"""
Shared utilities for the European Presidents Dataset project.
"""
import datetime as _dt
import re
import time
import unicodedata

RETRIEVED_AT = _dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def now_iso():
    return _dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def slugify(text):
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "_", text).strip("_").lower()
    return text


def make_id(prefix, *parts):
    return prefix + "_" + "_".join(slugify(str(p)) for p in parts if p is not None)


def polite_sleep(seconds=0.5):
    time.sleep(seconds)
