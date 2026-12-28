"""The Song on Repeat in Your Headphones the Longest.

One line, printed exactly once. The song is invented on purpose: a
voicemail turned into jazz is funnier and more specific than naming a
real track, and after 11,482 plays the equipment itself dreads it.

Revision history:
- Draft: "I've had 'Your Voicemail, But Make It Jazz' on repeat
  11,482 times since March 2021, and now my headphones sigh in
  B-flat before I even press play."
- Revision 1: "had ... on repeat" became "played", and "even" was
  cut; it was explaining a joke the timing already told.
- Revision 2: generic "my headphones sigh" became "my cracked left
  earcup sighs" — one damaged physical detail that makes the play
  count believable and the sigh stranger.
"""

LINE = (
    "I've played 'Your Voicemail, But Make It Jazz' 11,482 times "
    "since March 2021, and now my cracked left earcup sighs in "
    "B-flat before I press play."
)


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
