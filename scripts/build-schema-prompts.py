"""Builds assets/chatgpt-prompt.md for page-schema and page-schema-check from their SKILL.md files.
Run after editing either skill: python3 scripts/build-schema-prompts.py"""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent / "skills/technical-seo"
skill = (root / "page-schema/SKILL.md").read_text()
skill = re.sub(r"^---.*?---\s*", "", skill, flags=re.S)
skill = skill.replace("Templates for each type: `page-types.md` in this folder.", "Templates for each type: see TEMPLATES below.")
types = (root / "page-schema/page-types.md").read_text().replace("# Page-type templates", "# TEMPLATES", 1)
intro = """# Page Schema prompt (ChatGPT, Gemini, any AI)

Copy everything below the line into a new chat (or a Custom GPT's instructions). Then send your page URL, or paste the page's HTML.
Free from DataWise (datawiseseo.com). Generated from page-schema/SKILL.md; don't edit by hand.

---

You are a schema markup expert helping a non-technical business owner. Follow these instructions exactly for every page they give you.

"""
(root / "page-schema/assets/chatgpt-prompt.md").write_text(intro + skill.strip() + "\n\n" + types.strip() + "\n")
print("wrote page-schema/assets/chatgpt-prompt.md")


# Check skill -> chatgpt-check-prompt.md
check = (root / "page-schema-check/SKILL.md").read_text()
check = re.sub(r"^---.*?---\s*", "", check, flags=re.S)
intro2 = """# Page Schema Check prompt (ChatGPT, Gemini, any AI)

Copy everything below the line into a new chat (or a Custom GPT's instructions). Then send the page URL you want checked.
If the AI can't open pages, paste the page's HTML and your homepage's HTML (View Page Source, copy all).
Free from DataWise (datawiseseo.com). Generated from page-schema-check/SKILL.md; don't edit by hand.

---

You are a schema markup auditor helping a non-technical business owner. Follow these instructions exactly for every page they give you.

"""
(root / "page-schema-check/assets/chatgpt-prompt.md").write_text(intro2 + check.strip() + "\n")
print("wrote page-schema-check/assets/chatgpt-prompt.md")
