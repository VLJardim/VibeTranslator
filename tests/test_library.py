"""Check the downloadable skills, the role handoff and regeneration without an API."""

from contextlib import redirect_stderr, redirect_stdout
from io import BytesIO, StringIO
import json
from pathlib import Path
import re
import tempfile
import unittest
from zipfile import ZipFile

try:
    import tomllib
except ImportError:  # Python 3.10
    import tomli as tomllib

from scripts import build, package


AREAS = set("ai api automation cli data desktop embedded fullstack games infra mobile web".split())


class LibraryTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.skills = self.root / build.SKILLS
        self.agents = self.root / build.AGENTS
        with redirect_stdout(StringIO()):
            self.assertEqual(build.build(self.root), 0)

    def test_independent_skill_entry_points(self):
        skills = list(self.skills.glob("*/SKILL.md"))
        self.assertCountEqual([p.parent.name for p in skills],
                              ["vibe-translator", *[f"vibe-{slug}" for slug in AREAS]])
        for path in skills:
            with self.subTest(path=path):
                _, metadata, _ = build.read(path).split("---", 2)
                fields = dict(line.split(": ", 1) for line in metadata.strip().splitlines())
                self.assertEqual(fields["name"], path.parent.name)
                self.assertTrue(0 < len(json.loads(fields["description"])) <= 1024)
                self.assertEqual(fields["license"], "MIT")
                self.assertIn(build.read(build.ROOT / "LICENSE"), build.read(path))

    def test_router_operates_outside_the_repository(self):
        data = package.packages()["vibe-translator.zip"]
        with ZipFile(BytesIO(data)) as archive:
            self.assertIsNone(archive.testzip())
            self.assertEqual({name.split("/")[0] for name in archive.namelist()}, {"vibe-translator"})
            archive.extractall(self.root / "isolated")
        router = self.root / "isolated" / "vibe-translator"
        links = re.findall(r"\]\(([^)]+\.md)\)", build.read(router / "SKILL.md"))
        self.assertIn("references/make-no-mistakes.md", links)
        links.remove("references/make-no-mistakes.md")
        self.assertCountEqual(links, [f"references/{slug}.md" for slug in AREAS])
        for link in links:
            profile = (router / link).resolve()
            self.assertTrue(profile.is_relative_to(router.resolve()))
            source = build.Category.load(build.LIBRARY / "categories" / profile.name)
            self.assertIn(source.research, build.read(profile))
            self.assertIn(source.advice, build.read(profile))
        self.assertIn("$vibe-translator", build.read(router / "agents/openai.yaml"))

    def test_codex_archive_is_reproducible_and_contains_only_the_library(self):
        payload = package.packages()
        self.assertEqual(payload, package.packages())
        with ZipFile(BytesIO(payload["VibeTranslator-codex.zip"])) as archive:
            self.assertIsNone(archive.testzip())
            installed = {Path(p) for p in archive.namelist()}
            expected = {
                build.ROUTER / "SKILL.md", build.ROUTER / "agents/openai.yaml", build.ROUTER / "LICENSE",
                build.ROUTER / "references/make-no-mistakes.md", build.AGENTS / "vt_file_reviewer.toml",
            }
            for slug in AREAS:
                expected.add(build.ROUTER / f"references/{slug}.md")
                expected.add(build.SKILLS / f"vibe-{slug}/SKILL.md")
                for role in ["researcher", "advisor"]:
                    expected.add(build.AGENTS / f"vt_{slug}_{role}.toml")
            self.assertEqual(installed, expected)
            for path in installed:
                original = build.ROOT / "LICENSE" if path.name == "LICENSE" else self.root / path
                self.assertEqual(archive.read(path.as_posix()).decode(), original.read_text(encoding="utf-8"))

    def test_public_downloads_are_current_and_carry_the_license(self):
        notice = build.read(build.ROOT / "LICENSE")
        for name, payload in package.packages().items():
            path = build.ROOT / "downloads" / name
            with self.subTest(download=name):
                if path.suffix == ".txt":
                    text = path.read_text(encoding="utf-8")
                    self.assertEqual(text, payload.decode("utf-8"))
                    self.assertIn(notice, text)
                    continue
                # Different zlib versions may compress the same file differently.
                with ZipFile(path) as public, ZipFile(BytesIO(payload)) as fresh:
                    self.assertIsNone(public.testzip())
                    self.assertCountEqual(public.namelist(), fresh.namelist())
                    for entry in fresh.namelist():
                        self.assertEqual(public.read(entry), fresh.read(entry))
                    licenses = [p for p in public.namelist() if p.endswith("/LICENSE")]
                    self.assertEqual(len(licenses), 1)
                    self.assertEqual(public.read(licenses[0]).decode().strip(), notice)

    def test_portable_and_native_instructions_match(self):
        registered = {"vt_file_reviewer"}
        chat = build.read(self.root / build.PORTABLE)
        for shared in ["intake.md", "research.md", "advisor.md", "dispatch.md"]:
            self.assertEqual(chat.count(build.read(build.LIBRARY / shared)), 1)
        for slug in AREAS:
            profile = build.Category.load(build.LIBRARY / "categories" / f"{slug}.md")
            skill = build.read(self.skills / f"vibe-{slug}" / "SKILL.md")
            for role, detail in [("researcher", profile.research), ("advisor", profile.advice)]:
                with self.subTest(slug=slug, role=role):
                    name = f"vt_{slug}_{role}"
                    path = self.agents / f"{name}.toml"
                    agent = tomllib.loads(build.read(path))
                    self.assertEqual(agent["name"], name)
                    self.assertTrue(agent["description"].strip())
                    self.assertNotIn(name, registered)
                    registered.add(name)
                    instructions = agent["developer_instructions"].strip()
                    self.assertIn(detail, instructions)
                    self.assertIn(instructions, skill)
                    self.assertIn(f"`{name}`", skill)
                    self.assertEqual(chat.count(detail), 1)
                    self.assertEqual(chat.count(f"`{name}`"), 1)
        self.assertEqual(registered, {path.stem for path in self.agents.glob("*.toml")})

    def test_build_workflow_and_reviewer_travel_together(self):
        workflow = build.read(build.LIBRARY / "make-no-mistakes.md")
        reviewer = build.read(build.LIBRARY / "reviewer.md")
        agent = tomllib.loads(build.read(self.agents / "vt_file_reviewer.toml"))
        self.assertEqual(agent["name"], "vt_file_reviewer")
        self.assertEqual(agent["developer_instructions"].strip(), reviewer)
        self.assertIn(f"`{agent['name']}`", workflow)

        payload = package.packages()
        routes = {"chat": payload["VibeTranslator.txt"].decode("utf-8")}
        for name, prefix in [("vibe-translator.zip", ""), ("VibeTranslator-codex.zip", ".agents/skills/")]:
            with ZipFile(BytesIO(payload[name])) as archive:
                root = prefix + "vibe-translator/"
                skill = archive.read(root + "SKILL.md").decode("utf-8")
                self.assertIn("](references/make-no-mistakes.md)", skill)
                routes[name] = skill + archive.read(root + "references/make-no-mistakes.md").decode("utf-8")
        for slug in AREAS:
            routes[slug] = build.read(self.skills / f"vibe-{slug}" / "SKILL.md")
        for route, content in routes.items():
            with self.subTest(route=route):
                for source in ["intake.md", "dispatch.md"]:
                    self.assertEqual(content.count(build.read(build.LIBRARY / source)), 1)
                self.assertEqual(content.count(workflow), 1)
                self.assertEqual(content.count(reviewer), 1)

    def test_drift_detection_does_not_change_files(self):
        changed = self.agents / "vt_games_advisor.toml"
        missing = self.skills / "vibe-mobile" / "SKILL.md"
        stale = self.agents / "vt_retired_researcher.toml"
        stale.write_bytes(changed.read_bytes())
        changed.write_text("custom role", encoding="utf-8")
        missing.unlink()
        with redirect_stderr(StringIO()) as errors:
            self.assertEqual(build.build(self.root, check=True), 1)
        for path in [changed, missing, stale]:
            self.assertIn(path.name, errors.getvalue())
        self.assertFalse(missing.exists())
        with redirect_stderr(StringIO()):
            self.assertEqual(build.build(self.root), 1)
        self.assertEqual(build.read(changed), "custom role")
        self.assertTrue(missing.is_file())
        self.assertTrue(stale.is_file())

    def test_published_files_match_sources(self):
        with redirect_stdout(StringIO()):
            self.assertEqual(build.build(build.ROOT, check=True), 0)


if __name__ == "__main__":
    unittest.main()
