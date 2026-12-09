import unittest

from scripts.verify_gazette_pdfs import (
    DEFAULT_FILES,
    parse_entries,
    validate_attachment_url,
    validate_filename,
)


class ManifestValidationTests(unittest.TestCase):
    def test_default_manifest_includes_issue_13_attachments(self):
        entries = parse_entries(DEFAULT_FILES)
        self.assertEqual(len(entries), 17)
        self.assertIn(("goc-2026-o94.pdf", "https://github.com/user-attachments/files/36070006/goc-2026-o94.pdf"), entries)
        self.assertIn(("gaceta.pdf", "https://github.com/user-attachments/files/36070098/gaceta.pdf"), entries)

    def test_accepts_github_attachment_url(self):
        validate_attachment_url(
            "https://github.com/user-attachments/files/123456/example.pdf"
        )

    def test_rejects_other_hosts_and_paths(self):
        for url in (
            "https://example.com/user-attachments/files/a.pdf",
            "http://github.com/user-attachments/files/a.pdf",
            "https://github.com/owner/repo/file.pdf",
            "https://user@github.com/user-attachments/files/a.pdf",
            "https://github.com:443/user-attachments/files/a.pdf",
            "https://github.com/user-attachments/files/a.pdf?download=1",
        ):
            with self.subTest(url=url):
                with self.assertRaises(ValueError):
                    validate_attachment_url(url)

    def test_rejects_unsafe_filenames(self):
        for name in ("../file.pdf", "folder/file.pdf", ".hidden.pdf", "file.txt"):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    validate_filename(name)

    def test_parses_valid_entries_and_ignores_comments(self):
        entries = parse_entries(
            "# corpus\nexample.pdf|https://github.com/user-attachments/files/1/example.pdf\n"
        )
        self.assertEqual(len(entries), 1)
        self.assertEqual(entries[0][0], "example.pdf")

    def test_rejects_duplicate_names_case_insensitively(self):
        raw = (
            "Example.pdf|https://github.com/user-attachments/files/1/a.pdf\n"
            "example.PDF|https://github.com/user-attachments/files/2/b.pdf"
        )
        with self.assertRaisesRegex(ValueError, "duplicado"):
            parse_entries(raw)

    def test_rejects_duplicate_urls(self):
        url = "https://github.com/user-attachments/files/1/a.pdf"
        with self.assertRaisesRegex(ValueError, "URL duplicada"):
            parse_entries(f"a.pdf|{url}\nb.pdf|{url}")


if __name__ == "__main__":
    unittest.main()
