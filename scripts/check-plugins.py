#!/usr/bin/env python3
"""Check the Claude and ChatGPT plugins before publishing either.

The two are separate because their tools differ. This fails when a skill names a tool its
connection doesn't serve, when a link is broken, when files meant to be the same have drifted,
or when the ChatGPT manifest breaks one of OpenAI's submission limits.

The tool rules mirror lib/mcp/profiles.ts in Studio: change them together.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STUDIO_ONLY = {"launch_run", "resume_run", "request_go_live", "set_company_details",
               "approve_join_request", "reject_join_request"}
NOT_IN = {
    "claude": STUDIO_ONLY,
    "openai": STUDIO_ONLY | {"buy_phone_number", "search_phone_numbers", "connect_phone_number",
                             "get_billing_summary", "get_billing_activity", "set_low_balance_alert"},
}
# Edit one, copy it to the other. Files not listed differ on purpose.
SAME = ["build-agent/SKILL.md", "build-agent/references/definition.md", "build-agent/references/fixing.md",
        "test-agent/SKILL.md", "prepare-campaign/SKILL.md", "understand-results/references/outcomes.md"]
errors = []


def read(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f:
        return f.read()


for plugin, banned in NOT_IN.items():
    base = os.path.join(ROOT, plugin, "skills")
    skills = set(os.listdir(base))
    for d, _, files in os.walk(base):
        for name in files:
            path = os.path.join(d, name)
            rel = os.path.relpath(path, ROOT)
            text = read(rel)
            for t in banned:
                if re.search(r"\b%s\b" % t, text):
                    errors.append("%s: names %s, which this connection doesn't have" % (rel, t))
            for link in re.findall(r"\]\((?!https?:)([^)#]+)", text):
                if not os.path.exists(os.path.join(d, link)):
                    errors.append("%s: broken link %s" % (rel, link))
            for ref in re.findall(r"\*\*([a-z]+(?:-[a-z]+)+)\*\*", text):
                if ref not in skills:
                    errors.append("%s: points to a skill that isn't here: %s" % (rel, ref))
            if name == "SKILL.md":
                m = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", text)
                if not m or m.group(1) != os.path.basename(d):
                    errors.append("%s: bad header" % rel)
                elif len(m.group(2)) > 1024:
                    errors.append("%s: description over 1024 characters" % rel)

for f in SAME:
    if read("claude", "skills", f) != read("openai", "skills", f):
        errors.append("%s: differs between claude/ and openai/" % f)

o = json.loads(read("openai", "plugin.json"))["extensions"]["com.openai"]
i, cases = o["interface"], o["review"]["test_cases"]
for field, limit in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000)):
    if not 0 < len(i[field]) <= limit:
        errors.append("plugin.json: %s is %d characters, limit %d" % (field, len(i[field]), limit))
if len(i["defaultPrompt"]) > 3 or any(len(p) > 128 for p in i["defaultPrompt"]):
    errors.append("plugin.json: at most 3 starter prompts of 128 characters")
if (len(cases["positive"]), len(cases["negative"])) != (5, 3):
    errors.append("plugin.json: needs exactly 5 positive and 3 negative test cases")
for c in cases["positive"]:
    for t in re.split(r",\s*", c["tools_triggered"]):
        if t in NOT_IN["openai"]:
            errors.append("plugin.json: a test case expects %s" % t)
for p in (i["logo"], i["composerIcon"], o["onboardingSkill"]):
    if not os.path.exists(os.path.join(ROOT, "openai", p)):
        errors.append("plugin.json: missing file %s" % p)

market = json.loads(read(".claude-plugin", "marketplace.json"))
versions = {json.loads(read("claude", ".claude-plugin", "plugin.json"))["version"], market["version"],
            market["plugins"][0]["version"]}
if len(versions) != 1:
    errors.append("claude: plugin.json and marketplace.json give different versions: %s" % ", ".join(sorted(versions)))

print("\n".join(errors) if errors else "Both plugins OK")
sys.exit(1 if errors else 0)
