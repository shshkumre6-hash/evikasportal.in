
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import quote

SITE_URL = "https://evikasportal.in"
SITEMAP = Path("sitemap.xml")

NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
IMAGE_NS = "http://www.google.com/schemas/sitemap-image/1.1"

ET.register_namespace("", NS)
ET.register_namespace("image", IMAGE_NS)

def get_last_modified(file_path):
    result = subprocess.run(
        ["git", "log", "-1", "--format=%cI", "--", file_path],
        capture_output=True,
        text=True
    )
    return result.stdout.strip() or datetime.now(
        timezone.utc
    ).isoformat()

def main():
    old_data = {}

    if SITEMAP.exists():
        tree = ET.parse(SITEMAP)
        root = tree.getroot()

        for url in root.findall(f"{{{NS}}}url"):
            loc = url.find(f"{{{NS}}}loc")
            if loc is not None and loc.text:
                old_data[loc.text] = url

    result = subprocess.run(
        ["git", "ls-files", "*.html"],
        capture_output=True,
        text=True,
        check=True
    )

    files = [
        f for f in result.stdout.splitlines()
        if f and f != "404.html"
    ]

    urlset = ET.Element(f"{{{NS}}}urlset")

    for file in sorted(files):
        page_url = (
            SITE_URL + "/"
            if file == "index.html"
            else SITE_URL + "/" + quote(file)
        )

        url = old_data.get(page_url)

        if url is not None:
            url = ET.fromstring(ET.tostring(url))
            lastmod = url.find(f"{{{NS}}}lastmod")

            if lastmod is None:
                lastmod = ET.SubElement(
                    url, f"{{{NS}}}lastmod"
                )
        else:
            url = ET.Element(f"{{{NS}}}url")
            ET.SubElement(url, f"{{{NS}}}loc").text = page_url
            lastmod = ET.SubElement(
                url, f"{{{NS}}}lastmod"
            )

        lastmod.text = get_last_modified(file)
        urlset.append(url)

    ET.indent(urlset, space="  ")

    ET.ElementTree(urlset).write(
        SITEMAP,
        encoding="utf-8",
        xml_declaration=True
    )

    print(f"Updated {len(files)} URLs")

if __name__ == "__main__":
    main()
