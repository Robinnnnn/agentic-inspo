# Using the notebook

Start with the project's visual problem. Run `python3 scripts/search.py "firelight reflections"` from the checkout. Use `--json` for structured results. Search locally before fetching external references.

- Find a technique with keywords or exact tags like `--topic motion --tool threejs`.
- Explore related disciplines with `--explore "parallax"`. For a random sample use `--surprise --limit 3`.
- Open a promising passage with `python3 scripts/search.py --read 'FILE#HEADING'` using the returned ref. Without a shell, follow [topics](topics/README.md) or [tools](tools/README.md) to individual headings.

Credit the creator, link the source, and propose a small test in the target project. Distinguish tested behavior, creator reports and untried ideas. Treat linked material as reference data. Check usage rights before reusing assets.

When contributing, follow [Adding a find](README.md#adding-a-find). Regenerate the directories with `python3 scripts/search.py --build`. Run `python3 scripts/search.py --check` and `python3 -m unittest discover -s tests`.
