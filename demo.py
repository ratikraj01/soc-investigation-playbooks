# AI-assisted educational portfolio demo; independently review before operational use.
"""Authentication triage playbook generator. Synthetic evidence only.
Run: python demo.py [--self-test]. Outputs Markdown; no automatic containment.
"""
import argparse
from datetime import datetime
import unittest

def assess(events):
    ordered = sorted(events, key=lambda x:datetime.fromisoformat(x["time"].replace("Z","+00:00")))
    failures = [e for e in ordered if e["code"] == 4625]
    successes = [e for e in ordered if e["code"] == 4624]
    correlated = [(f,s) for f in failures for s in successes
                  if f["user"]==s["user"] and f["host"]==s["host"] and
                  0 <= (datetime.fromisoformat(s["time"]) - datetime.fromisoformat(f["time"])).total_seconds() <= 900]
    priority = "High review priority" if correlated else "Review authentication baseline" if failures else "No failed logons observed"
    lines = ["# Synthetic authentication triage report", "", "## Assessment", "",
             priority, "", f"Failed logons: {len(failures)}; successful logons: {len(successes)}.",
             "", "## Timeline (input timezone retained)", ""]
    lines += [f"- {e['time']} | {e['code']} | {e['host']} | {e['user']} | ref {e['id']}" for e in ordered]
    lines += ["","## Analyst follow-up","",
              "- Validate logon type, source identity and account baseline.",
              "- Review endpoint and identity telemetry; assess account scope.",
              "- Document alternative explanations and request authorized containment if warranted.",
              "- A correlated success is not itself proof of compromise."]
    return "\n".join(lines)

def fixture():
    return [{"id":"E01","time":"2026-01-01T12:00:00+00:00","code":4625,"host":"LAB-DC","user":"demo"},
            {"id":"E02","time":"2026-01-01T12:02:00+00:00","code":4624,"host":"LAB-DC","user":"demo"}]

class Tests(unittest.TestCase):
    def test_correlated(self):
        self.assertIn("High review priority", assess(fixture()))
    def test_different_user(self):
        e=fixture(); e[1]["user"]="other"
        self.assertNotIn("High review priority", assess(e))
    def test_late_success(self):
        e=fixture(); e[1]["time"]="2026-01-01T13:00:00+00:00"
        self.assertNotIn("High review priority", assess(e))
    def test_empty(self):
        self.assertIn("No failed logons observed",assess([]))

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    if p.parse_args().self_test:
        unittest.main(argv=["demo"],verbosity=2)
    else:
        print(assess(fixture()))
