"""Ecommerce Growth Toolkit — bundles 11 ecommerce skills.

Auto-registers every skills/<name>/SKILL.md so it is loadable via
skill_view("ecommerce-toolkit:<name>").
"""

from pathlib import Path


def register(ctx):
    skills_dir = Path(__file__).resolve().parent / "skills"
    for skill_md in sorted(skills_dir.glob("*/SKILL.md")):
        name = skill_md.parent.name
        try:
            ctx.register_skill(name, skill_md)
        except Exception:
            # A bad skill shouldn't break loading of its siblings.
            pass
