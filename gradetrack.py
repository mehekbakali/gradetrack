"""GradeTrack command-line application."""

import argparse
import sys

from grades import (
    calculate_weighted_grade,
    get_letter_grade,
    calculate_required_final,
    validate_percentage,
)
from storage import GradeStorage


def build_parser():
    """Define the available commands and arguments."""
    parser = argparse.ArgumentParser(
        description="Track course grades and calculate target exam scores."
    )

    parser.add_argument(
        "--file",
        default="grades.json",
        help="Path to the grade data file",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_course = subparsers.add_parser("add-course", help="Add a course")
    add_course.add_argument("course")

    add_grade = subparsers.add_parser("add-grade", help="Add a grade category")
    add_grade.add_argument("course")
    add_grade.add_argument("category")
    add_grade.add_argument("grade", type=float)
    add_grade.add_argument("weight", type=float)

    subparsers.add_parser("list-courses", help="List saved courses")

    show = subparsers.add_parser("show", help="Show course grades")
    show.add_argument("course")

    subparsers.add_parser("summary", help="Show all course averages")

    target = subparsers.add_parser("target", help="Calculate required final score")
    target.add_argument("course")
    target.add_argument("--grade", type=float, required=True)
    target.add_argument("--weight", type=float, required=True)

    remove = subparsers.add_parser("remove-course", help="Remove a course")
    remove.add_argument("course")

    return parser


def require_course(courses, name):
    """Return a course's categories or raise an error."""
    if name not in courses:
        raise ValueError(f"Course '{name}' does not exist.")

    return courses[name]


def main(argv=None):
    """Run GradeTrack and return an exit status."""
    parser = build_parser()
    args = parser.parse_args(argv)
    storage = GradeStorage(args.file)

    try:
        courses = storage.load()

        if args.command == "add-course":
            name = args.course.strip()

            if not name:
                raise ValueError("Course name cannot be empty.")

            if name in courses:
                raise ValueError(f"Course '{name}' already exists.")

            courses[name] = []
            storage.save(courses)
            print(f"Added course: {name}")

        elif args.command == "add-grade":
            categories = require_course(courses, args.course)
            name = args.category.strip()

            if not name:
                raise ValueError("Category name cannot be empty.")

            validate_percentage(args.grade)
            validate_percentage(args.weight)

            if args.weight == 0:
                raise ValueError("Category weight must be greater than zero.")

            if any(c["name"].lower() == name.lower() for c in categories):
                raise ValueError("Grade category already exists.")

            new_category = {
                "name": name,
                "grade": args.grade,
                "weight": args.weight,
            }

            calculate_weighted_grade(categories + [new_category])

            categories.append(new_category)
            storage.save(courses)
            print(f"Added grade: {name} ({args.grade:.2f}%)")

        elif args.command == "list-courses":
            if not courses:
                print("No courses found.")
            else:
                for name in sorted(courses):
                    print(name)

        elif args.command == "show":
            categories = require_course(courses, args.course)

            print(f"Course: {args.course}")

            if not categories:
                print("No grades recorded.")
            else:
                for category in categories:
                    print(
                        f"{category['name']}: "
                        f"{category['grade']:.2f}% "
                        f"(weight: {category['weight']:.2f}%)"
                    )

                average = calculate_weighted_grade(categories)
                total_weight = sum(c["weight"] for c in categories)

                print(f"Total recorded weight: {total_weight:.2f}%")
                print(f"Current grade: {average:.2f}% ({get_letter_grade(average)})")

        elif args.command == "summary":
            if not courses:
                print("No courses found.")
            else:
                print("GradeTrack Course Summary")

                for name, categories in sorted(courses.items()):
                    if not categories:
                        print(f"{name}: No grades recorded")
                    else:
                        average = calculate_weighted_grade(categories)
                        print(f"{name}: {average:.2f}% ({get_letter_grade(average)})")

        elif args.command == "target":
            categories = require_course(courses, args.course)

            if not categories:
                raise ValueError("Record grades before calculating a target.")

            validate_percentage(args.weight)
            total_weight = sum(c["weight"] for c in categories)

            if abs(total_weight + args.weight - 100) > 0.000001:
                raise ValueError(
                    "Recorded category weights and final exam weight must total 100."
                )

            current = calculate_weighted_grade(categories)
            required = calculate_required_final(
                current, args.grade, args.weight
            )

            print(f"Course: {args.course}")
            print(f"Current grade: {current:.2f}%")
            print(f"Target grade: {args.grade:.2f}%")
            print(f"Final exam weight: {args.weight:.2f}%")

            if required > 100:
                print(f"Required final score: {required:.2f}%")
                print("Target is not achievable with a score of 100% or less.")
            elif required <= 0:
                print("Required final score: 0.00%")
                print("Target is already secured.")
            else:
                print(f"Required final score: {required:.2f}%")

        elif args.command == "remove-course":
            require_course(courses, args.course)
            del courses[args.course]
            storage.save(courses)
            print(f"Removed course: {args.course}")

        return 0

    except (ValueError, OSError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
