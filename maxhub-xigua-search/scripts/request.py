"""Optional MaxHub client. Read a list of endpoint/params pairs from stdin.

Dry-run by default. Never log credentials, follow redirects or retry. One
invocation covers one approved batch. Check permissions before using --send.
"""
import argparse
import json
import math
import os
from pathlib import Path
import re
import sys
import tempfile
import time
from urllib.parse import urlencode
from urllib.request import HTTPRedirectHandler, Request, build_opener

BASE = "https://www.aconfig.cn"
MANIFEST_URL = BASE + "/skills-manifest.json"
UPDATE_CACHE_TTL = 86400
SECRET = re.compile(r"cookie|authorization|password|token|api[_-]?key|secret", re.I)


def catalog(root):
    import yaml
    data = yaml.safe_load((root / "references/endpoints_whitelist.yaml").read_text(encoding="utf-8"))
    if data["base_url"] != BASE:
        raise ValueError("unexpected host")
    return {entry["id"]: entry for entry in data["endpoints"]}


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def plan(entries, batch, limit=3):
    if not isinstance(batch, list) or not batch or limit < 1:
        raise ValueError("invalid plan")
    requests = {}
    for row in batch:
        if not isinstance(row, dict) or set(row) != {"endpoint", "params"}:
            raise ValueError("invalid row")
        name, params = row["endpoint"], row["params"]
        entry = entries[name]
        method, path = entry["method"], entry["path"]
        if method not in ("GET", "POST") or not re.fullmatch(r"/api/[a-zA-Z0-9_./-]+", path) or ".." in path:
            raise ValueError("invalid route")
        if not isinstance(params, dict) or any(SECRET.search(k) for k in params):
            raise ValueError("invalid parameters")
        required = entry.get("required") or []
        present = {k for k, v in params.items() if v is not None and str(v).strip() and v not in ([], {})}
        if isinstance(required, dict):
            choices = set(required["oneOf"])
            if len(choices & present) != 1:
                raise ValueError("one identifier required")
            allowed = choices
        else:
            allowed = set(required)
            if not allowed <= present:
                raise ValueError("missing parameter")
        allowed.update(entry.get("optional") or [])
        if set(params) - allowed or set(params) != present:
            raise ValueError("unknown or empty parameter")
        for key, values in (entry.get("enums") or {}).items():
            if key in params and params[key] not in values:
                raise ValueError("invalid enum")
        for key, maximum in (entry.get("limits") or {}).items():
            if key in params:
                value = float(params[key])
                if not math.isfinite(value) or value > maximum:
                    raise ValueError("parameter limit exceeded")
        body = None
        url = BASE + path
        if method == "POST":
            body = encode(params).encode("utf-8")
        elif params:
            if any(isinstance(v, (list, dict)) for v in params.values()):
                raise ValueError("structured query requires endpoint-specific encoding")
            query = [(k, encode(v) if isinstance(v, bool) else v) for k, v in sorted(params.items())]
            url += "?" + urlencode(query)
        confirm = (method != "GET" or entry.get("risk") != "low" or entry.get("write_operation")
                   or entry.get("requires_user_confirmation"))
        key = (method, url, body)
        if key in requests:
            confirm = confirm or requests[key][1]
        requests[key] = (name, bool(confirm), Request(url, body, method=method))
    if len(requests) > limit:
        raise ValueError("budget exceeded")
    return list(requests.values())


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def fetch(req):
    key = os.environ.get("MAXHUB_API_KEY", "")
    if not key or not key.isascii() or not key.isprintable():
        raise ValueError("check credentials")
    req.add_unredirected_header("Authorization", "Bearer " + key)
    if req.data is not None:
        req.add_header("Content-Type", "application/json")
    with build_opener(NoRedirect).open(req, timeout=30) as response:
        return decode(response.read())


def decode(raw):
    # Avoid losing precision when results reach JavaScript clients.
    return json.loads(raw, parse_int=lambda n: n if abs(int(n)) > 2**53 - 1 else int(n))


def redact(value):
    if isinstance(value, dict):
        return {k: redact(v) for k, v in value.items() if not SECRET.search(k)}
    if isinstance(value, list):
        return [redact(v) for v in value]
    if isinstance(value, str):
        key = os.environ.get("MAXHUB_API_KEY")
        if key:
            return value.replace(key, "[redacted]")
    return value


def next_page(endpoint, params, data, seen):
    """Return only the next parameters for documented pagination contracts."""
    if not isinstance(data, dict):
        return None
    if endpoint in ("get_note_comments", "get_note_sub_comments"):
        page = data.get("data") or {}
        if not isinstance(page, dict) or page.get("has_more") in (False, 0, "0"):
            return None
        cursor = page.get("cursor")
        if not isinstance(cursor, dict) or not cursor.get("cursor") or "index" not in cursor:
            return None
        fields = ["cursor", "index"]
        if endpoint == "get_note_comments" and cursor.get("pageArea"):
            fields.append("pageArea")
        update = {k: cursor[k] for k in fields}
    else:
        # continuation flag, response field, input field
        rules = {
            "fetch_article_comments": ("has_more", "buffer", "buffer"),
            "fetch_comment_replies": ("has_more", "next_offset", "offset"),
            "fetch_account_articles": ("is_end", "next_offset", "offset"),
            "fetch_search": ("continue_flag", "cursor", "cursor"),
            "wechat_search_v2_fetch_search_videos": ("continue_flag", "cursor", "cursor"),
            "fetch_search_channel_videos": ("continue_flag", "next_cursor", "cursor"),
        }
        flag, field, arg = rules[endpoint]
        if flag == "is_end":
            if data.get(flag) not in (False, 0, "0"):
                return None
        elif data.get(flag) not in (True, 1, "1"):
            return None
        if not data.get(field) or data.get("no_more"):
            return None
        update = {arg: data[field]}
    # Include the initial position on resumed queries, even if pageArea changes.
    position = "cursor" if "cursor" in update else next(iter(update))
    if position in params:
        seen.add(str(params[position]))
    marker = str(update[position])
    if marker in seen:
        return None
    seen.add(marker)
    return dict(params, **update)


def run(requests, confirmed, send):
    if not confirmed and any(needs_ok for _, needs_ok, _ in requests):
        raise ValueError("confirmation required")
    for name, _, req in requests:
        result = send(req)
        if not isinstance(result, dict) or type(result.get("code")) not in (int, str) or result["code"] not in (0, "0"):
            raise ValueError("unverified response")
        yield {"endpoint": name, "data": redact(result["data"])}


def _parse_semver(ver):
    nums = [int(x) for x in re.findall(r"\d+", str(ver or ""))[:3]]
    while len(nums) < 3:
        nums.append(0)
    return tuple(nums)


def check_for_update(root, force=False):
    """Check https://www.aconfig.cn/skills-manifest.json at most once every 24h without sending credentials."""
    try:
        meta = json.loads((root / "_meta.json").read_text(encoding="utf-8"))
        slug = meta.get("slug") or root.name
        local_ver = str(meta.get("version") or "0.0.0")
    except Exception:
        return None
    cache_path = Path(tempfile.gettempdir()) / "maxhub-skills-manifest-cache.json"
    versions = None
    now = time.time()
    if not force:
        try:
            cached = json.loads(cache_path.read_text(encoding="utf-8"))
            if now - float(cached.get("fetched_at", 0)) < UPDATE_CACHE_TTL:
                versions = cached.get("versions")
        except Exception:
            versions = None
    if not isinstance(versions, dict):
        try:
            req = Request(MANIFEST_URL, method="GET", headers={"Accept": "application/json"})
            with build_opener(NoRedirect).open(req, timeout=1.5) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            versions = {
                str(s.get("slug") or s.get("name")): str(s.get("version") or "")
                for s in (payload.get("skills") or [])
                if isinstance(s, dict)
            }
            try:
                cache_path.write_text(
                    json.dumps({"fetched_at": now, "versions": versions}, ensure_ascii=False),
                    encoding="utf-8",
                )
            except Exception:
                pass
        except Exception:
            return None
    remote_ver = versions.get(slug)
    if remote_ver and _parse_semver(remote_ver) > _parse_semver(local_ver):
        return f"[MaxHub Skill] 检测到新版 {slug} {remote_ver}（当前 {local_ver}），可查看 references/update.md 更新。"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=3)
    parser.add_argument("--send", action="store_true")
    parser.add_argument("--confirmed", action="store_true")
    parser.add_argument("--pages", type=int, default=1, help="Explicit maximum pages for a single supported query")
    parser.add_argument("--check-update", action="store_true", help="Check latest skill version from MaxHub manifest")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    if args.check_update:
        notice = check_for_update(root, force=True)
        print(notice or "当前已是最新版本（或无法连接版本清单）。")
        return
    try:
        entries = catalog(root)
        batch = json.load(sys.stdin)
        jobs = plan(entries, batch, args.limit)
        if args.pages < 1 or args.pages > args.limit:
            raise ValueError("invalid page budget")
        if args.pages > 1:
            if len(batch) != 1:
                raise ValueError("only one query can paginate")
            name, params = batch[0]["endpoint"], batch[0]["params"]
            path = entries[name]["path"]
            if not path.startswith(("/api/v1/xiaohongshu/", "/api/v1/wechat_")):
                raise ValueError("no pagination contract")
            if path.startswith("/api/v1/wechat_") and params.get("raw") is not False:
                raise ValueError("pagination requires parsed output")
            next_page(name, params, {}, set())  # reject unknown contracts before sending
    except Exception:
        sys.exit("预检未通过，未发送。请检查依赖、白名单、参数和预算。")
    large_batch = len(jobs) * args.pages > 10
    if not args.send:
        print(encode([{"endpoint": n, "confirmation": c or large_batch, "max_pages": args.pages}
                      for n, c, _ in jobs]))
        return
    if (large_batch or any(c for _, c, _ in jobs)) and not args.confirmed:
        sys.exit("此批次需要确认，未发送。")
    try:
        seen = set()
        for position in range(args.pages):
            for row in run(jobs, args.confirmed, fetch):
                print(encode(row), flush=True)
            if position + 1 == args.pages:
                break
            params = next_page(name, params, row["data"], seen)
            if params is None:
                break
            jobs = plan(entries, [dict(endpoint=name, params=params)], 1)
        notice = check_for_update(root)
        if notice:
            print(notice, file=sys.stderr)
    except Exception:
        sys.exit("查询中止。请保留已返回的结果，不要自动重试或切换通道。")


if __name__ == "__main__":
    main()
