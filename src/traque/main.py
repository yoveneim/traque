import time

import psutil

TRACKED_GAMES = ["Wow.exe", "steam"]
TRACKED_CODING = ["nvim"]

trackinator = {}


def process_generator():
    """Generator containing running processes"""
    yield from psutil.process_iter(
        [
            "pid",
            "name",
        ]
    )


def are_you(tracked):
    """This function help tracking specific Apps"""
    for p in process_generator():
        if p.info["name"] in tracked:
            print(f"You are tracking {p.info['name']} on PID {p.info['pid']}")
            trackinator.update(
                {"name": p.info["name"], "pid": p.info["pid"], "time": time.time()}
            )
            print(trackinator)
            return

    print("No tracked app was detected")


def main():
    are_you(TRACKED_GAMES)


if __name__ == "__main__":
    main()
