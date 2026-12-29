
from tools import (
    search_clue,
    decode_message,
    check_alibi,
    travel_time
)

print("\n========== AGENT BYTE TOOL TESTING ==========\n")

# Test 1: Search evidence
print("TEST 1: SEARCH CLUE")
result = search_clue("note")
print(result)
assert any(c["id"] == "C3" for c in result["matches"])

# Test 2: Decode secret message
print("\nTEST 2: DECODE MESSAGE")
message = "FUXPEV OHDG WR D TXLHW SODFH"
decoded = decode_message(message, 3)
print("Decoded message:", decoded)
assert decoded == "CRUMBS LEAD TO A QUIET PLACE"

# Test 3: Check suspect alibi
print("\nTEST 3: CHECK ALIBI")
alibi = check_alibi("Librarian Loss")
print(alibi)
assert alibi["confirmed_until"] == "13:10"

# Test 4: Calculate travel time
print("\nTEST 4: TRAVEL TIME")
travel = travel_time("Library")
print(travel)
assert travel["minutes"] == 8

# Test 5: Invalid suspect
print("\nTEST 5: INVALID SUSPECT")
invalid = check_alibi("Unknown Person")
print(invalid)
assert "valid_suspects" in invalid

print("\n============================================")
print("ALL TESTS PASSED SUCCESSFULLY!")
print("Agent Byte's four tools are working.")
print("============================================")
