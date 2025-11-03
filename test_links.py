import pytest
from bs4 import BeautifulSoup
import os

def find_html_files(directory):
    html_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith(".html"):
                html_files.append(os.path.join(root, file))
    return html_files

def test_no_broken_links():
    html_files = find_html_files(".")
    for html_file in html_files:
        with open(html_file, "r") as f:
            soup = BeautifulSoup(f, "html.parser")
            for link in soup.find_all("a"):
                href = link.get("href")
                if href and not href.startswith("http"):
                    assert os.path.exists(href), f"Broken link in {html_file}: {href}"