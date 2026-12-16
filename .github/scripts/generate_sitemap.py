import re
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

def git_date(file_path):
    result = subprocess.run(
        ["git", "log", "-1", "--format=%cI", "--", file_path],
        capture_output=True,
        text=True,
        check=True
    )
    return result.stdout.strip()

def tracked_files(pattern):
    result = subprocess.run(
        ["git", "ls-files", "--", pattern],
        capture_output=True,
        text=True,
        check=True
    )
    return [item for item in result.stdout.splitlines() if item]

def add_url(urlset, old_data, page_url, source_file):
    old_url = old_data.get(page_url)

    if old_url is not None:
        url = ET.fromstring(ET.tostring(old_url))
        lastmod = url.find(f"{{{NS}}}lastmod")
    else:
        url = ET.Element(f"{{{NS}}}url")
        ET.SubElement(url, f"{{{NS}}}loc").text = page_url
        lastmod = None

    if lastmod is None:
        lastmod = ET.SubElement(url, f"{{{NS}}}lastmod")

    date = git_date(source_file)
    if date:
        lastmod.text = date
    elif lastmod.text is None:
        lastmod.text = datetime.now(timezone.utc).date().isoformat()

    urlset.append(url)

def main():
    old_data = {}

    if SITEMAP.exists():
        tree = ET.parse(SITEMAP)
        root = tree.getroot()
        for url in root.findall(f"{{{NS}}}url"):
            loc = url.find(f"{{{NS}}}loc")
            if loc is not None and loc.text:
                old_data[loc.text] = url

    urlset = ET.Element(f"{{{NS}}}urlset")

    # Existing standalone HTML pages remain in the sitemap.
    html_files = tracked_files("*.html")
    for file in sorted(html_files):
        if file == "404.html" or file == "page-template.html":
            continue
        if file.startswith("_") or file.startswith("components/"):
            continue

        page_url = (
            SITE_URL + "/"
            if file == "index.html"
            else SITE_URL + "/" + quote(file, safe="/")
        )
        add_url(urlset, old_data, page_url, file)

    # Jekyll posts use the permalink pattern /:title.html.
    post_files = tracked_files("_posts/*.md")
    for file in sorted(post_files):
        match = re.match(r"^\d{4}-\d{2}-\d{2}-(.+)\.md$", Path(file).name)
        if not match:
            continue
        slug = match.group(1)
        page_url = SITE_URL + "/" + quote(slug) + ".html"
        add_url(urlset, old_data, page_url, file)

    ET.indent(urlset, space="  ")
    ET.ElementTree(urlset).write(
        SITEMAP,
        encoding="utf-8",
        xml_declaration=True
    )
    print(f"Sitemap updated: {len(urlset)} URLs (HTML pages + Jekyll posts)")

if __name__ == "__main__":
    main()
