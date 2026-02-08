#!/usr/bin/env python3
"""Interactive CLI to exercise the Lovable demo API.

Usage:
    python run.py                    # interactive menu
    python run.py --list-users       # quick one-shot commands
    python run.py --list-submissions
"""

import argparse
import json
import sys

from api import SubmissionsAPI, UsersAPI, TeamsAPI


def pp(resp):
    """Pretty-print an API response."""
    print(f"\n  Status: {resp.status_code}")
    try:
        print(json.dumps(resp.json(), indent=2, default=str))
    except Exception:
        print(resp.text)
    print()


def input_or_skip(prompt, required=False):
    val = input(prompt).strip()
    if not val and required:
        print("  This field is required.")
        return input_or_skip(prompt, required=True)
    return val or None


# ── Menus ────────────────────────────────────────────────────

def users_menu(api: UsersAPI):
    while True:
        print("\n=== Users ===")
        print("  1) List all users")
        print("  2) Get user by ID")
        print("  3) Create user")
        print("  4) Update user")
        print("  5) Delete user")
        print("  0) Back")
        choice = input("Choice: ").strip()

        if choice == "1":
            pp(api.list_all())
        elif choice == "2":
            uid = input_or_skip("  User ID or USR-xxx: ", required=True)
            pp(api.get_by_id(uid))
        elif choice == "3":
            email = input_or_skip("  Email (required): ", required=True)
            first = input_or_skip("  First name: ")
            last = input_or_skip("  Last name: ")
            kwargs = {}
            if first:
                kwargs["first_name"] = first
            if last:
                kwargs["last_name"] = last
            pp(api.create(email, **kwargs))
        elif choice == "4":
            uid = input_or_skip("  User ID: ", required=True)
            fields = {}
            for f in ("email", "first_name", "last_name", "phone", "bio"):
                v = input_or_skip(f"  {f} (enter to skip): ")
                if v:
                    fields[f] = v
            if fields:
                pp(api.update(uid, **fields))
            else:
                print("  No fields to update.")
        elif choice == "5":
            uid = input_or_skip("  User ID: ", required=True)
            pp(api.delete(uid))
        elif choice == "0":
            break


def submissions_menu(api: SubmissionsAPI):
    while True:
        print("\n=== Submissions ===")
        print("  1) List all submissions")
        print("  2) Get submission by ID")
        print("  3) Create submission")
        print("  4) Update submission")
        print("  5) Delete submission")
        print("  6) Filter by status")
        print("  7) Search submissions")
        print("  0) Back")
        choice = input("Choice: ").strip()

        if choice == "1":
            pp(api.list_all())
        elif choice == "2":
            sid = input_or_skip("  Submission ID: ", required=True)
            pp(api.get_by_id(sid))
        elif choice == "3":
            title = input_or_skip("  Title (required): ", required=True)
            desc = input_or_skip("  Description: ")
            status = input_or_skip("  Status (Draft/Submitted/Under Review/Accepted/Rejected): ")
            pp(api.create(title, description=desc, status=status))
        elif choice == "4":
            sid = input_or_skip("  Submission ID: ", required=True)
            fields = {}
            for f in ("title", "description", "status", "submission_date"):
                v = input_or_skip(f"  {f} (enter to skip): ")
                if v:
                    fields[f] = v
            if fields:
                pp(api.update(sid, **fields))
            else:
                print("  No fields to update.")
        elif choice == "5":
            sid = input_or_skip("  Submission ID: ", required=True)
            pp(api.delete(sid))
        elif choice == "6":
            status = input_or_skip("  Status: ", required=True)
            pp(api.list_all(status=status))
        elif choice == "7":
            q = input_or_skip("  Search term: ", required=True)
            pp(api.list_all(search=q))
        elif choice == "0":
            break


def teams_menu(teams: TeamsAPI, submissions: SubmissionsAPI):
    while True:
        print("\n=== Teams ===")
        print("  1) List team members for a submission")
        print("  2) Add team member")
        print("  3) Update member role")
        print("  4) Remove team member")
        print("  0) Back")
        choice = input("Choice: ").strip()

        if choice == "1":
            sid = input_or_skip("  Submission ID: ", required=True)
            pp(teams.list_members(sid))
        elif choice == "2":
            sid = input_or_skip("  Submission ID: ", required=True)
            uid = input_or_skip("  User ID: ", required=True)
            rid = input_or_skip("  Role ID: ", required=True)
            pp(teams.add_member(sid, uid, rid))
        elif choice == "3":
            sid = input_or_skip("  Submission ID: ", required=True)
            mid = input_or_skip("  Member ID: ", required=True)
            rid = input_or_skip("  New Role ID: ", required=True)
            pp(teams.update_role(sid, mid, rid))
        elif choice == "4":
            sid = input_or_skip("  Submission ID: ", required=True)
            mid = input_or_skip("  Member ID: ", required=True)
            pp(teams.remove_member(sid, mid))
        elif choice == "0":
            break


def main():
    parser = argparse.ArgumentParser(description="Lovable API Tester")
    parser.add_argument("--list-users", action="store_true", help="List all users")
    parser.add_argument("--list-submissions", action="store_true", help="List all submissions")
    args = parser.parse_args()

    users = UsersAPI()
    submissions = SubmissionsAPI()
    teams = TeamsAPI()

    # One-shot commands
    if args.list_users:
        pp(users.list_all())
        return
    if args.list_submissions:
        pp(submissions.list_all())
        return

    # Interactive menu
    print("Lovable API Tester")
    print("==================")
    while True:
        print("\nMain Menu")
        print("  1) Users")
        print("  2) Submissions")
        print("  3) Teams")
        print("  0) Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            users_menu(users)
        elif choice == "2":
            submissions_menu(submissions)
        elif choice == "3":
            teams_menu(teams, submissions)
        elif choice == "0":
            print("Bye!")
            break


if __name__ == "__main__":
    main()
