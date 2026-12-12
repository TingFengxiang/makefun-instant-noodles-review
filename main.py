#!/usr/bin/env python3
"""Instant-noodle review, built beat by beat."""

REVIEW_BEATS = (
    "★★☆☆☆",
    "Third packet this week at 2 a.m.; he calls me dinner,",
    "but I'm really the deadline he's boiling instead of sleeping.",
)


def assemble_review(beats=REVIEW_BEATS):
    assembled = ""
    for beat in beats:
        assembled = beat if not assembled else assembled + " " + beat
    return assembled


def emit_review():
    print(assemble_review())


if __name__ == "__main__":
    emit_review()
