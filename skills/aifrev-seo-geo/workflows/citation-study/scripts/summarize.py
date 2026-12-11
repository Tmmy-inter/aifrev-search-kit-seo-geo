"""Count tracked source destinations once per observed answer, entirely offline."""

import argparse
import json
from datetime import datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit


def require(condition, message):
    if not condition:
        raise ValueError(message)


def label(value):
    require(isinstance(value, str) and value.strip(), "expected a nonempty string")
    return value.strip()


def destination(url):
    parts = urlsplit(label(url))
    require(parts.scheme in ("http", "https") and parts.hostname and parts.username is None,
            "expected a public HTTP(S) URL without credentials")
    port = parts.port if parts.port is not None else (443 if parts.scheme == "https" else 80)
    origin = (parts.scheme, parts.hostname, port)
    path = unquote(parts.path).rstrip("/")
    require("\\" not in url and "\\" not in path and not {".", ".."}.intersection(path.split("/")),
            "resolve ambiguous URL paths before counting")
    return origin, path


def load_targets(targets):
    sites, pages, repos, posts = set(), set(), set(), set()
    for channel in ("site", "page", "repo", "social"):
        urls = targets.get("page", []) if channel == "page" else targets[channel]
        require(isinstance(urls, list), f"{channel} targets must be a list")
        for url in urls:
            origin, path = destination(url)
            require(not urlsplit(url).query, "use target URLs without query parameters")
            if channel == "site":
                require(not path, "site targets must be origins")
                sites.add(origin)
            elif channel == "page":
                require(origin in sites and path, "use a case page under a listed site origin")
                pages.add((origin, path))
            elif channel == "repo":
                require(origin[1] == "github.com" and len(path.split("/")) == 3 and "//" not in path,
                        "use a GitHub project root with owner and repository")
                repos.add((origin, path.lower()))
            else:
                require(path, "use the path of a specific social post")
                posts.add((origin, path))
    require(sites or repos or posts, "at least one target is required")
    return sites, pages, repos, posts


def count_answer(row, totals, targets):
    if "unavailable" in row:
        label(row["unavailable"])
        require("urls" not in row and "mention" not in row, "unavailable row contains answer data")
        totals["unavailable"] += 1
        return

    require(isinstance(row["mention"], bool) and isinstance(row["urls"], list),
            "an observed answer needs a boolean mention and a URL list")
    sites, pages, repos, posts = targets
    hits = set()
    for url in row["urls"]:
        origin, path = destination(url)
        if origin in sites:
            hits.add("site")
        if (origin, path) in pages:
            hits.add("page")
        if (origin, "/".join(path.lower().split("/")[:3])) in repos:
            hits.add("repo")
        if (origin, path) in posts:
            hits.add("social")

    totals["observed"] += 1
    totals["mention"] += row["mention"]
    totals["mention_only"] += row["mention"] and not hits
    totals["no_sources"] += not row["urls"]
    for channel in hits:
        totals[channel] += 1


def summarize(data):
    targets = load_targets(data["targets"])
    require(isinstance(data["observations"], list) and data["observations"], "expected observations")
    groups, seen = {}, set()
    for index, row in enumerate(data["observations"], 1):
        try:
            identifier = label(row["id"])
            require(identifier not in seen, "duplicate observation ID")
            seen.add(identifier)
            time = datetime.fromisoformat(label(row["time"]).replace("Z", "+00:00"))
            require(time.tzinfo is not None, "time needs a UTC offset")
            question = data["questions"][label(row["question"])]
            label(question["text"])
            require(question["kind"] in ("case", "brand"), "invalid question kind")
            dimensions = {key: label(row[key]) for key in ("wave", "platform", "locale", "question")}
            key = tuple(dimensions.values())
            if key not in groups:
                groups[key] = dict(dimensions, kind=question["kind"], observed=0, unavailable=0,
                                   mention=0, mention_only=0, no_sources=0, site=0,
                                   page=0 if data["targets"].get("page") else None, repo=0, social=0)
            count_answer(row, groups[key], targets)
        except (ValueError, KeyError, TypeError) as error:
            raise ValueError(f"observation {index}: {error}") from error
    return list(groups.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    args = parser.parse_args()
    try:
        results = summarize(json.loads(args.ledger.read_text(encoding="utf-8")))
    except (OSError, ValueError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(json.dumps(results, ensure_ascii=False, indent=2))
