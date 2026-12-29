
import json
from pathlib import Path


CASE_FILE = Path(__file__).resolve().parent / "case_file.json"


def load_case():
    """Load the latest detective case data from case_file.json."""
    if not CASE_FILE.exists():
        raise FileNotFoundError("case_file.json was not found.")

    with open(CASE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def search_clue(keyword: str) -> dict:
    """
    Search the case file for clues matching a keyword.
    Searches both clue keywords and clue text without considering
    uppercase or lowercase letters. Use this when investigating evidence.
    """
    if not keyword.strip():
        return {"matches": [], "message": "Please provide a search keyword."}

    try:
        case = load_case()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        return {"error": str(error)}

    matches = []

    for clue in case.get("clues", []):
        clue_keywords = " ".join(clue.get("keywords", []))
        clue_text = clue.get("text", "")

        if (keyword.casefold() in clue_keywords.casefold()
                or keyword.casefold() in clue_text.casefold()):
            matches.append({
                "id": clue.get("id"),
                "text": clue.get("text"),
                "source": clue.get("source"),
                "reliability": clue.get("reliability")
            })

    if not matches:
        return {
            "matches": [],
            "message": f"No clues found for '{keyword}'."
        }

    return {"matches": matches}


def decode_message(text: str, shift: int) -> str:
    """
    Decode a Caesar cipher message using the supplied shift.
    Use this when a secret encrypted message is discovered.
    """
    if not isinstance(shift, int):
        raise ValueError("Shift must be an integer.")

    shift = shift % 26
    decoded = ""

    for char in text:
        if char.isalpha() and char.isascii():
            base = ord("A") if char.isupper() else ord("a")
            decoded += chr((ord(char) - base - shift) % 26 + base)
        else:
            decoded += char

    return decoded


def check_alibi(suspect: str) -> dict:
    """
    Check a suspect's confirmed location, start time, end time
    and evidence source. Use this to determine whether a suspect
    could have reached the cafeteria during the theft.
    """
    try:
        case = load_case()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        return {"error": str(error)}

    alibis = case.get("alibis", {})
    suspects = case.get("suspects", [])

    matching_name = next(
        (name for name in alibis if name.casefold() == suspect.strip().casefold()),
        None
    )

    if matching_name is None:
        return {
            "error": f"Unknown suspect: {suspect}",
            "valid_suspects": suspects
        }

    alibi = alibis[matching_name]

    return {
        "suspect": matching_name,
        "place": alibi.get("place"),
        "confirmed_from": alibi.get("confirmed_from"),
        "confirmed_until": alibi.get("confirmed_until"),
        "source": alibi.get("source")
    }


def travel_time(place: str) -> dict:
    """
    Find the walking time from a location to the cafeteria.
    Use this when calculating whether a suspect could reach the
    crime scene before or during the theft.
    """
    try:
        case = load_case()
    except (OSError, json.JSONDecodeError, ValueError) as error:
        return {"error": str(error)}

    travel_data = case.get("travel_minutes_to_scene", {})

    matching_place = next(
        (name for name in travel_data if name.casefold() == place.strip().casefold()),
        None
    )

    if matching_place is None:
        return {
            "error": f"Unknown location: {place}",
            "valid_places": list(travel_data.keys())
        }

    return {
        "place": matching_place,
        "destination": case.get("scene"),
        "minutes": travel_data[matching_place]
    }

def list_suspects() -> dict:
    """
    Return all suspects and the crime scene directly from
    case_file.json. Use this before starting an investigation
    so that no suspect is missed, including in a new case.
    """

    try:
        case = load_case()

        return {
            "case_title": case.get("case_title"),
            "scene": case.get("scene"),
            "suspects": case.get("suspects", [])
        }

    except (OSError, ValueError) as error:
        return {"error": str(error)}

from datetime import datetime, timedelta


def add_minutes(time: str, minutes: int) -> dict:
    """
    Add minutes to a clock time using Python.
    Use this to calculate the earliest possible arrival
    instead of doing clock arithmetic mentally.
    """
    try:
        if not isinstance(minutes, int) or isinstance(minutes, bool):
            return {"error": "Minutes must be an integer."}

        start = datetime.strptime(time, "%H:%M")
        result = start + timedelta(minutes=minutes)

        return {
            "original_time": time,
            "minutes_added": minutes,
            "result": result.strftime("%H:%M")
        }

    except ValueError:
        return {"error": "Invalid time. Expected HH:MM format."}


def reveal_late_clue() -> dict:
    """
    Reveal the late anonymous clue from the case file.
    Use this only after producing the initial verdict.
    Never reveal late clues during the initial investigation.
    """
    try:
        case = load_case()
        clues = case.get("late_clues", [])

        return {
            "count": len(clues),
            "late_clues": clues
        }

    except (OSError, ValueError) as error:
        return {"error": str(error)}
