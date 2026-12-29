
import json
import math
from copy import deepcopy
from datetime import datetime
from pathlib import Path
from typing import Any


NOTEBOOK_FILE = Path(__file__).resolve().parent / "case_notebook.json"


# ==========================================
# SHORT-TERM MEMORY
# ==========================================

class ShortTermMemory:
    """
    Stores recent conversation messages in RAM.
    This memory disappears when the application closes.
    """

    def __init__(self, max_messages: int = 12):
        if max_messages < 1:
            raise ValueError("Memory limit must be at least 1.")

        self.max_messages = max_messages
        self.messages: list[dict[str, Any]] = []

    def remember_turn(self, turn_messages):
        self.messages.extend(deepcopy(turn_messages))
        self._trim()

    def get_messages(self):
        return deepcopy(self.messages)

    def _trim(self):
        if len(self.messages) > self.max_messages:
            self.messages = self.messages[-self.max_messages:]

            while self.messages and self.messages[0].get("role") != "user":
                self.messages.pop(0)

    def clear(self):
        self.messages.clear()

    def count(self):
        return len(self.messages)


# ==========================================
# LONG-TERM MEMORY
# ==========================================

VALID_NOTE_KINDS = {
    "clue",
    "suspect_status",
    "hypothesis"
}


def load_notebook():
    """Load permanent notes from the JSON notebook."""

    if not NOTEBOOK_FILE.exists():
        NOTEBOOK_FILE.write_text("[]", encoding="utf-8")
        return []

    try:
        with open(NOTEBOOK_FILE, "r", encoding="utf-8") as file:
            notes = json.load(file)

        if not isinstance(notes, list):
            raise ValueError("Notebook must contain a JSON list.")

        return notes

    except json.JSONDecodeError as error:
        raise ValueError("Notebook contains invalid JSON.") from error


def write_notebook(notes):
    """Save all notebook notes permanently."""

    with open(NOTEBOOK_FILE, "w", encoding="utf-8") as file:
        json.dump(notes, file, indent=4, ensure_ascii=False)


def save_note(
    kind: str,
    text: str,
    source: str,
    confidence: float
) -> dict:
    """
    Save an important finding permanently.

    Kinds: clue, suspect_status, hypothesis.
    Every note stores its source, confidence, status,
    ID and timestamp.
    """

    kind = kind.strip().lower()
    text = text.strip()
    source = source.strip()

    if kind not in VALID_NOTE_KINDS:
        return {
            "error": "Invalid note kind.",
            "valid_kinds": list(VALID_NOTE_KINDS)
        }

    if not text or not source:
        return {"error": "Text and source are required."}

    try:
        confidence = float(confidence)
    except (ValueError, TypeError):
        return {"error": "Confidence must be a number."}

    if not math.isfinite(confidence) or not 0 <= confidence <= 1:
        return {"error": "Confidence must be between 0 and 1."}

    try:
        notes = load_notebook()

        existing_ids = [
            note.get("id", 0)
            for note in notes
            if isinstance(note.get("id"), int)
        ]

        next_id = max(existing_ids, default=0) + 1

        new_note = {
            "id": next_id,
            "kind": kind,
            "text": text,
            "source": source,
            "confidence": confidence,
            "status": "active",
            "retract_reason": None,
            "timestamp": datetime.now().astimezone().isoformat()
        }

        notes.append(new_note)
        write_notebook(notes)

        return {
            "message": "Note saved successfully.",
            "note": new_note
        }

    except (OSError, ValueError) as error:
        return {"error": str(error)}



def recall_notes(
    kind: str | None = None,
    keyword: str | None = None,
    include_retracted: bool = False
) -> dict:
    """
    Retrieve notes from the permanent notebook.

    Can filter by note kind or keyword.
    Retracted notes are excluded by default.
    """

    try:
        notes = load_notebook()

        if kind is not None:
            kind = kind.strip().lower() or None

            if kind is not None and kind not in VALID_NOTE_KINDS:
                return {
                    "error": "Invalid note kind.",
                    "valid_kinds": list(VALID_NOTE_KINDS)
                }

        if keyword is not None:
            keyword = keyword.strip() or None

        results = []

        for note in notes:

            if not include_retracted and note.get("status") != "active":
                continue

            if kind and note.get("kind") != kind:
                continue

            if keyword:
                search_text = (
                    str(note.get("text", "")) + " " +
                    str(note.get("source", ""))
                )

                if keyword.casefold() not in search_text.casefold():
                    continue

            results.append(note)

        return {
            "count": len(results),
            "notes": results
        }

    except (OSError, ValueError) as error:
        return {"error": str(error)}



def retract_note(note_id: int, reason: str) -> dict:
    """
    Retract an outdated or contradicted note without deleting it.

    The original note remains in the notebook.
    Its status changes to retracted and the reason is recorded.
    """

    reason = reason.strip()

    if not reason:
        return {"error": "A retraction reason is required."}

    try:
        notes = load_notebook()

        for note in notes:

            if note.get("id") == note_id:

                if note.get("status") == "retracted":
                    return {
                        "message": "This note is already retracted.",
                        "note": note
                    }

                note["status"] = "retracted"
                note["retract_reason"] = reason
                note["retracted_at"] = (
                    datetime.now().astimezone().isoformat()
                )

                write_notebook(notes)

                return {
                    "message": "Note retracted successfully.",
                    "note": note
                }

        return {
            "error": f"No note found with ID {note_id}."
        }

    except (OSError, ValueError) as error:
        return {"error": str(error)}
