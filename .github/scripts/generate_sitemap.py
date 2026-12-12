
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import quote

SITE_URL = "https://evikasportal.in"
SITEMAP = Path("sitemap.xml")

EXCLUDED = {"404.html"}

def get_last_modified(file_path):
    result = subprocess.run(
        ["git", "log", "-1", "--format=%cI", "--", file_path],
        capture_output=True,
        text=True
    )

    if result.stdout.strip():
        return result.stdout.strip()

    return datetime.now(timezone.utc).isoformat()

def main():
    result = subprocess.run(
        ["git", "ls-files", "*.html"],
        capture_output=True,
        text=True,
        check=True
    )

    files = sorted(
        f for f in result.stdout.splitlines()
        if f and f not in EXCLUDED
    )

    urlset = ET.Element(
        "urlset",
        xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
    )

    for file in files:
        url = ET.SubElement(urlset, "url")

        if file == "index.html":
            page_url = SITE_URL + "/"
        else:
            page_url = SITE_URL + "/" + quote(file)

        ET.SubElement(url, "loc").text = page_url

        lastmod = get_last_modified(file)
        ET.SubElement(url, "lastmod").text = lastmod

    tree = ET.ElementTree(urlset)
    ET.indent(tree, space="  ")
    tree.write(
        SITEMAP,
        encoding="utf-8",
        xml_declaration=True
    )

    print(f"Sitemap updated: {len(files)} HTML pages")

if __name__ == "__main__":
    main()
