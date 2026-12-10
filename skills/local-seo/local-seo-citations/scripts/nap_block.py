"""Emit a ready-to-paste NAP block from client.md, and flag what's missing.

Every citation must carry the SAME name / address / phone (NAP). Inconsistent
NAP is the #1 local-citation mistake. This pulls the canonical NAP out of the
client knowledge base so the operator pastes identical details into every
directory, and loudly flags any field that's still blank or a placeholder.

Usage:
  python nap_block.py --client clients/<name>
"""
import argparse, os, re

# Fields that make up the NAP a directory will ask for, in submission order.
FIELDS = [
    ("name", "Business name"),
    ("address", "Address"),
    ("phone", "Phone"),
    ("domain", "Website"),
]

# A value is "missing" if empty, a placeholder, or carries an [ASK] marker.
PLACEHOLDER = re.compile(r"^\s*$|\[ASK|confirm|TBD|TODO", re.I)


def fm_value(md, key):
    m = re.search(rf"^{key}:\s*(.*)$", md, re.M)
    if not m:
        return None
    # strip surrounding quotes and trailing inline comments
    v = m.group(1).strip()
    v = re.sub(r"\s+#.*$", "", v).strip().strip('"').strip("'")
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--client", required=True)
    a = ap.parse_args()
    path = os.path.join(os.path.expanduser(a.client), "client.md")
    md = open(path).read()

    block, missing = [], []
    for key, label in FIELDS:
        val = fm_value(md, key)
        if val and key == "domain" and not val.startswith("http"):
            val = "https://" + val
        if not val or PLACEHOLDER.match(val):
            missing.append(label)
            block.append(f"{label}: <MISSING, get from client>")
        else:
            block.append(f"{label}: {val}")

    print("=== Canonical NAP, paste IDENTICALLY into every directory ===")
    print("\n".join(block))
    print()
    if missing:
        print(f"⚠️  {len(missing)} field(s) still needed before submitting: "
              + ", ".join(missing))
        print("   Do NOT start submissions until NAP is complete, fixing "
              "inconsistent listings later is slow and hurts ranking.")
    else:
        print("✅ NAP complete. Safe to submit the same details everywhere.")


if __name__ == "__main__":
    main()
