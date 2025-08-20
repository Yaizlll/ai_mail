import os
import pytest
from ai_mail.core import EmailParser, EmailEntry


# Directory containing test files
TEST_DATA_DIR = os.path.join(os.path.dirname(__file__), "test_data")


# ------------------------------------------------------------------------------
# Helper to list test files
# ------------------------------------------------------------------------------

def get_test_file(filename: str) -> str:
    """Return the absolute path to a test file given its name."""
    return os.path.join(TEST_DATA_DIR, filename)


# ------------------------------------------------------------------------------
# Tests for parsing .eml files
# ------------------------------------------------------------------------------

@pytest.mark.parametrize("filename", [
    "simple_email.eml",
    "multipart_email.eml",
    "html_threaded_email.eml"
])
def test_parse_eml_file(filename):
    """Test parsing of .eml files with different formats (plain, multipart, HTML thread)."""
    file_path = get_test_file(filename)
    parser = EmailParser(file_path)
    entries = parser.parse()

    assert isinstance(entries, list)
    assert all(isinstance(entry, EmailEntry) for entry in entries)
    assert len(entries) >= 1

    first = entries[0]
    assert first.sender != ""
    assert isinstance(first.to, list)
    assert first.subject is not None
    assert isinstance(first.body, str)
    assert isinstance(first.thread_position, int)


# ------------------------------------------------------------------------------
# Tests for parsing .msg files
# ------------------------------------------------------------------------------

@pytest.mark.parametrize("filename", [
    "basic_outlook_message.msg",
    "threaded_html_outlook.msg"
])
def test_parse_msg_file(filename):
    """Test parsing of .msg files using extract_msg."""
    file_path = get_test_file(filename)
    parser = EmailParser(file_path)
    entries = parser.parse()

    assert isinstance(entries, list)
    assert all(isinstance(entry, EmailEntry) for entry in entries)
    assert len(entries) >= 1

    first = entries[0]
    assert first.sender != ""
    assert isinstance(first.to, list)
    assert isinstance(first.subject, str)
    assert isinstance(first.body, str)
    assert isinstance(first.thread_position, int)


# ------------------------------------------------------------------------------
# Optional: Test extract_emails_in_body
# ------------------------------------------------------------------------------

def test_extract_emails_in_body():
    """Test email extraction from the email body content."""
    entry = EmailEntry(
        file_name="test.eml",
        date="2023-01-01T12:00:00",
        sender="test@example.com",
        to=["a@example.com"],
        cc=[],
        bcc=[],
        subject="Test",
        body="Contact us at support@example.com or hello@domain.org.",
        body_html="",
        attachments=[],
        message_id="id",
        in_reply_to="",
        references="",
        thread_position=0,
    )
    emails = entry.extract_emails_in_body()
    assert set(emails) == {"support@example.com", "hello@domain.org"}
