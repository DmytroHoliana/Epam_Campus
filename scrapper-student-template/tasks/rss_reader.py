from argparse import ArgumentParser
from typing import List, Optional, Sequence
import requests
import xml.etree.ElementTree as ET
import json as json_lib
import html


class UnhandledException(Exception):
    pass


def _get_text(parent, tag: str) -> Optional[str]:
    element = parent.find(tag)
    if element is not None and element.text:
        return html.unescape(element.text.strip())
    return None


def rss_parser(
    xml: str,
    limit: Optional[int] = None,
    json: bool = False,
) -> List[str]:

    try:
        root = ET.fromstring(xml)
    except ET.ParseError:
        raise ValueError("Invalid XML format")

    channel = root.find("channel")
    if channel is None:
        raise ValueError("Invalid RSS format")

    channel_data = {
        "title": _get_text(channel, "title"),
        "link": _get_text(channel, "link"),
        "description": _get_text(channel, "description"),
        "language": _get_text(channel, "language"),
        "lastBuildDate": _get_text(channel, "lastBuildDate"),
        "pubDate": _get_text(channel, "pubDate"),
        "managingEditor": _get_text(channel, "managingEditor"),
        "categories": [
            html.unescape(cat.text.strip())
            for cat in channel.findall("category")
            if cat.text
        ],
    }

    items = []
    for item in channel.findall("item"):
        item_data = {
            "title": _get_text(item, "title"),
            "author": _get_text(item, "author"),
            "pubDate": _get_text(item, "pubDate"),
            "link": _get_text(item, "link"),
            "description": _get_text(item, "description"),
            "categories": [
                html.unescape(cat.text.strip())
                for cat in item.findall("category")
                if cat.text
            ],
        }
        items.append(item_data)

    if limit is not None:
        items = items[:limit]

    if json:
        output = {}

        if channel_data["title"] is not None:
            output["title"] = channel_data["title"]

        if channel_data["link"] is not None:
            output["link"] = channel_data["link"]

        if channel_data["description"] is not None:
            output["description"] = channel_data["description"]

        if channel_data["language"] is not None:
            output["language"] = channel_data["language"]

        if channel_data["lastBuildDate"] is not None:
            output["lastBuildDate"] = channel_data["lastBuildDate"]

        if channel_data["pubDate"] is not None:
            output["pubDate"] = channel_data["pubDate"]

        if channel_data["categories"]:
            output["category"] = channel_data["categories"]

        if channel_data["managingEditor"] is not None:
            output["managingEditor"] = channel_data["managingEditor"]

        if items:
            output["items"] = []
            for item in items:
                obj = {}
                for key in ["title", "author", "pubDate", "link", "description"]:
                    if item.get(key) is not None:
                        obj[key] = item[key]
                if item["categories"]:
                    obj["category"] = item["categories"]
                output["items"].append(obj)

        return [json_lib.dumps(output, indent=2)]

    result = []

    if channel_data["title"]:
        result.append(f"Feed: {channel_data['title']}")

    if channel_data["link"]:
        result.append(f"Link: {channel_data['link']}")

    if channel_data["lastBuildDate"]:
        result.append(f"Last Build Date: {channel_data['lastBuildDate']}")

    if channel_data["pubDate"]:
        result.append(f"Publish Date: {channel_data['pubDate']}")

    if channel_data["language"]:
        result.append(f"Language: {channel_data['language']}")

    if channel_data["categories"]:
        result.append(f"Categories: {', '.join(channel_data['categories'])}")

    if channel_data["managingEditor"]:
        result.append(f"Editor: {channel_data['managingEditor']}")

    if channel_data["description"]:
        result.append(f"Description: {channel_data['description']}")

    if items:
        result.append("")

    for item in items:
        if item["title"]:
            result.append(f"Title: {item['title']}")
        if item["author"]:
            result.append(f"Author: {item['author']}")
        if item["pubDate"]:
            result.append(f"Published: {item['pubDate']}")
        if item["link"]:
            result.append(f"Link: {item['link']}")
        if item["categories"]:
            result.append(f"Categories: {', '.join(item['categories'])}")
        if item["description"]:
            result.append("")
            result.append(item["description"])
        result.append("")

    return result


def main(argv: Optional[Sequence] = None):
    parser = ArgumentParser(
        prog="rss_reader",
        description="Pure Python command-line RSS reader.",
    )

    parser.add_argument("source", help="RSS URL", type=str, nargs="?")
    parser.add_argument("--json", help="Print result as JSON in stdout", action="store_true")
    parser.add_argument("--limit", help="Limit news topics if this parameter provided", type=int)

    args = parser.parse_args(argv)

    xml = requests.get(args.source).text

    try:
        print("\n".join(rss_parser(xml, args.limit, args.json)))
        return 0
    except Exception as e:
        raise UnhandledException(e)


if __name__ == "__main__":
    main()