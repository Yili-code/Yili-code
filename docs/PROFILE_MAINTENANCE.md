# Profile maintenance

Edit project details in `data/projects.json`. Each item maps to one project heading and one SVG in each theme. Use the repository name as `repo`. Use one of the diagram names in `scripts/build_profile.py`, or add one when the shape explains a different mechanism.

Run `python scripts/build_profile.py` and then `python scripts/build_profile.py --check` from the repository root. Review the generated README and images together before committing. The check also parses every SVG. CI uses the same command with read-only permissions.

Theme colors, diagram paths, the introduction, and contribution links live in the generator. Use `git revert` on the profile commit to restore the previous README and remove the additions in one change.

Further changes should verify linked evidence and any time-sensitive statuses before publishing.
