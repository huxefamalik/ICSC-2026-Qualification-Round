import sys
from collections import defaultdict

def processGame(events, H):
    """
    events: list of tuples (player, frame, attack_value)
        player: 1 or 2
        frame: non-negative integer
        attack_value: positive integer
    H: starting HP for both players

    Returns: [hp1, hp2] with each clamped to min 0
    """
    # Group events by frame so that every attack landing on the same frame
    # is applied atomically, before any KO check is performed.
    events_by_frame = defaultdict(list)
    for player, frame, attack_value in events:
        events_by_frame[frame].append((player, attack_value))

    hp1, hp2 = H, H

    # Process frames in increasing order (stable w.r.t. original relative
    # order is irrelevant here since same-frame events are grouped together).
    for frame in sorted(events_by_frame.keys()):
        # KO check happens ONLY between frames, i.e. only once every event
        # belonging to the previous frame has already been fully applied.
        if hp1 <= 0 or hp2 <= 0:
            break

        # Apply every event of this frame before checking for a KO again.
        for player, attack_value in events_by_frame[frame]:
            if player == 1:
                hp2 -= attack_value
            else:
                hp1 -= attack_value

    return [max(hp1, 0), max(hp2, 0)]


# --- Main execution block. DO NOT MODIFY ---
if __name__ == "__main__":
    try:
        H = int(input().strip())
        n = int(input().strip())
        events = []
        for _ in range(n):
            parts = input().strip().split()
            events.append((int(parts[0]), int(parts[1]), int(parts[2])))

        result = processGame(events, H)
        print(f"{result[0]} {result[1]}")

    except ValueError as e:
        print(f"Input Error: {e}", file=sys.stderr)
        sys.exit(1)
    except EOFError:
        print("Error: Not enough input lines provided.", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}", file=sys.stderr)
        sys.exit(1)
