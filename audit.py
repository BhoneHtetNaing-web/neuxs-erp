import ast
import csv
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path.cwd()
ADDONS = ROOT / "addons"

print("=" * 65)
print(" NEXUS ERP 19 - TECHNICAL AUDIT")
print("=" * 65)

addons = sorted(p for p in ADDONS.iterdir() if p.is_dir())
names = {p.name for p in addons}
errors = []
warnings = []
manifests = {}

# 1. Python syntax
print("\n[1] PYTHON SYNTAX")
py_files = list(ADDONS.rglob("*.py"))
for f in py_files:
    try:
        compile(f.read_text(encoding="utf-8"), str(f), "exec")
    except Exception as e:
        errors.append(f"PYTHON: {f}: {e}")

print(f"Python files: {len(py_files)}")
print("Syntax errors:", len([e for e in errors if e.startswith("PYTHON:")]))

# 2. Addon structure and manifests
print("\n[2] ADDON STRUCTURE & MANIFESTS")

required = [
    "__init__.py",
    "__manifest__.py",
    "models",
    "security",
    "views",
    "data",
    "wizard",
    "report",
    "tests",
]

for addon in addons:
    missing = []
    for item in required:
        path = addon / item
        if not path.exists():
            missing.append(item)

    if missing:
        warnings.append(f"{addon.name}: Missing {', '.join(missing)}")

    manifest_file = addon / "__manifest__.py"

    if manifest_file.exists():
        try:
            manifest = ast.literal_eval(
                manifest_file.read_text(encoding="utf-8")
            )

            if not isinstance(manifest, dict):
                raise ValueError("Manifest must be a dictionary")

            manifests[addon.name] = manifest

            version = manifest.get("version")
            depends = manifest.get("depends", [])

            print(
                f"{addon.name}: version={version}, "
                f"depends={depends}"
            )

            if not str(version).startswith("19.0."):
                errors.append(
                    f"VERSION: {addon.name}: Invalid version {version}"
                )

            if not isinstance(depends, list):
                errors.append(
                    f"DEPENDENCY: {addon.name}: depends must be a list"
                )
                continue

            for dep in depends:
                if dep.startswith("nexus_") and dep not in names:
                    errors.append(
                        f"DEPENDENCY: {addon.name}: Missing {dep}"
                    )

        except Exception as e:
            errors.append(f"MANIFEST: {addon.name}: {e}")

    else:
        errors.append(f"MANIFEST: {addon.name}: Missing manifest")

# 3. Internal dependency cycles
print("\n[3] DEPENDENCY VALIDATION")

graph = {
    name: [
        d for d in manifest.get("depends", [])
        if d in names
    ]
    for name, manifest in manifests.items()
}

visited = set()
active = set()
cycles = []

def visit(node, path):
    if node in active:
        cycles.append(" -> ".join(path + [node]))
        return

    if node in visited:
        return

    active.add(node)

    for dep in graph.get(node, []):
        visit(dep, path + [node])

    active.remove(node)
    visited.add(node)

for name in graph:
    visit(name, [])

for cycle in cycles:
    errors.append(f"DEPENDENCY CYCLE: {cycle}")

print("Dependency cycles:", len(cycles))

# 4. XML validation
print("\n[4] XML VALIDATION")
xml_files = list(ADDONS.rglob("*.xml"))

for f in xml_files:
    try:
        ET.parse(f)
    except Exception as e:
        errors.append(f"XML: {f}: {e}")

print("XML files:", len(xml_files))

# 5. Security CSV validation
print("\n[5] SECURITY CSV VALIDATION")
csv_files = list(ADDONS.rglob("ir.model.access.csv"))

for f in csv_files:
    try:
        with f.open(encoding="utf-8-sig", newline="") as file:
            reader = csv.reader(file)
            header = next(reader, [])

            expected = [
                "id", "name", "model_id:id",
                "group_id:id", "perm_read",
                "perm_write", "perm_create", "perm_unlink"
            ]

            if header != expected:
                errors.append(
                    f"CSV HEADER: {f}: {header}"
                )

    except Exception as e:
        errors.append(f"CSV: {f}: {e}")

print("Access CSV files:", len(csv_files))

# 6. Root infrastructure files
print("\n[6] INFRASTRUCTURE FILES")

root_files = [
    "docker-compose.yml",
    ".env.example",
    "README.md",
    "LICENSE",
    "CHANGELOG.md",
    "config/odoo.conf",
    "deployment/docker/Dockerfile",
    "deployment/docker/requirements.txt",
]

for item in root_files:
    exists = (ROOT / item).exists()
    print(f"{'FOUND' if exists else 'MISSING'}: {item}")

    if not exists:
        warnings.append(f"ROOT FILE MISSING: {item}")

# 7. Summary
print("\n" + "=" * 65)
print(" AUDIT SUMMARY")
print("=" * 65)

print("Addons:", len(addons))
print("Valid manifests:", len(manifests))
print("Python files:", len(py_files))
print("XML files:", len(xml_files))
print("Access CSV files:", len(csv_files))
print("ERRORS:", len(errors))
print("WARNINGS:", len(warnings))

if errors:
    print("\n--- ERRORS ---")
    for e in errors:
        print("[ERROR]", e)

if warnings:
    print("\n--- WARNINGS ---")
    for w in warnings:
        print("[WARNING]", w)

print("\nAUDIT FINISHED")