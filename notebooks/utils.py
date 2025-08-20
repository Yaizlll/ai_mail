from pathlib import Path
from ai_mail.core import parse_email
from ai_mail.utils import to_dataframe
import logging

logger = logging.getLogger(__name__)

def collect_email_files(root_dir):
    """
    Recursively search all subdirectories under `root_dir` for .eml and .msg files.

    Args:
        root_dir (str or Path): The root folder containing email files.

    Returns:
        list[Path]: List of all .eml and .msg files found.
    """
    try:
        root = Path(root_dir)
        if not root.exists():
            logger.error(f"Directory {root_dir} does not exist.")
            return []
        files = list(root.rglob("*.eml")) + list(root.rglob("*.msg"))
        logger.info(f"Found {len(files)} email files in {root_dir}")
        return files
    except Exception as e:
        logger.exception("Error while collecting email files.")
        return []
    

def parse_email_files(file_list):
    """
    Parse all email files into structured entries and a DataFrame.

    Args:
        file_list (list[Path]): List of email file paths.

    Returns:
        tuple: (DataFrame with parsed data, list of raw entries for PDF export)
    """
    all_entries = []
    for filepath in file_list:
        _, entries = parse_email(filepath)
        if entries:  # Vérifie que entries n'est pas vide ou None
            all_entries.extend(entries)
        else:
            logger.warning(f"No entries extracted from {filepath}")

    try:
        if not all_entries:
            logger.warning("No entries extracted from any file.")
            return None, []

        df = to_dataframe(all_entries)
        logger.info(f"Extracted {len(df)} entries from {len(file_list)} files.")
        return df, all_entries
    except Exception as e:
        logger.exception("Failed to convert parsed entries to DataFrame.")
        return None, []