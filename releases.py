#!/usr/bin/env python
r"""Get releases for a GitHub repository via its API.

Usage:
    releases [--help | options] <repo>

Arguments:
  <repo>  : `user/repository` or `org/repository`

Options:
  -l TOKEN, --login TOKEN     : `user:TOKEN`|`TOKEN` for private API login.
      Will look for $GITHUB_API_TOKEN if not specified
  -u URL, --url URL           : default:
      https://api.github.com/repos/{REPO}/releases
  -o OUT, --output OUT        : output file
      re.sub(r'\W', '_', <repo>).FMT will be (re)written to disk
  -d TYPE, --downloads TYPE   : Download links type [default: none]|full|ext
      N.B.: `ext` also doubles list indentation for other markdown flavours
  --log LVL      : logging level [default: INFO]
"""
from __future__ import print_function
from argopt import argopt
import re
from os import getenv
import json
import logging
try:
    from urllib.request import Request, urlopen
except ImportError:
    from urllib2 import Request, urlopen
from base64 import b64encode
from tqdm import tqdm
__author__ = "Casper da Costa-Luis <tqdm@caspersci.uk.to>"
__licence__ = "MPLv2.0"
__license__ = __licence__

log = logging.getLogger(__name__)
RE_NW = re.compile(r"\W+")
RE_ISSUES = re.compile(r"(?<!\[)(#)([\d]+)(?![\]\d])", flags=re.M)
RE_ISSUES_EXT = re.compile(
    r"(?<!\[)([\w-]+\/[\w-]+)(#)([\d]+)(?![\]\d])", flags=re.M)
RE_BULLET = re.compile(r"^( +)([-+*] )", flags=re.M)
EMOJI_CLASSES = [
    (":" + c + ": ", re.compile("\\b(" + r + ")\\b", flags=re.I))
    for c, r in [
        ("zap", "overhead|speed|perf(ormance)|time|optim(al|ise)"),  # perf
        ("tada", "(expose|create)d?|new|(add|improv)(e(d|ments)?)?|support"),  # add
        ("adhesive_bandage", "(bug)?fix(e[sd])?"),  # fix
        ("warning", "deprecated?|warn(ing)?"),  # break
        ("hammer_and_pick",  "re(work|factor)(ing)?|architecture"),  # mod
        ("broom", "clean|tidy|lint(ing)?|remove"),  # tidy
        ("hammer_and_wrench", (  # misc
            "framework|verbos(e|ity)|log(g(ing|er)?)?"
            "|deploy(ments?|ing)?|maintenance|ci")),
        ("blue_book", (  # doc
            "doc(s?|uments?|umentation)|examples?|readme|contributi(ng|ons?)"
            "|licen[sc]e|metadata|badges?|logos?|pages?|demo(nstrations?|s?)?")),
        ("construction", "safe(ty|r)?|secur(e|ity)"),  # safety
        ("mag", "test(s|ing)?"),  # test
        ("hammer", ".+"),  # default
    ]]


def emojify_line(line):
    for c, r in EMOJI_CLASSES:
        if r.search(line):
            return c


def emojify(body):
    return '\n'.join(
        i[:2] + emojify_line(i) + i[2:] if i[:2] == "- " else i
        for i in body.split('\n')
    )


def urlread_auth(url, login=None, decode=True):
    request = Request(url)
    if login:
        request.add_header('Authorization',
                           b'Basic ' + b64encode(login.encode()))
    res = urlopen(request).read()
    return res.decode() if decode else res


def filter_release(data):
    return [i for i in data if i["body"].strip() and not i["draft"]]


def filter_asset(data):
    data["name"] = data["name"].rsplit('.', 1)[-1]
    return data


def format_release(data, repo, assets='none'):
    """
    assets  : str, [default: none]|full|ext
      Use 'ext' for just file extensions.
    """
    data["body"] = data["body"].strip().replace("\r\n", "\n")
    data["body"] = emojify(data["body"])
    issues = RE_ISSUES.findall(data["body"])
    issues += RE_ISSUES_EXT.findall(data["body"])
    if issues:
        data["body"] = RE_ISSUES_EXT.sub(r"[\1\2\3]", data["body"])
        data["body"] = RE_ISSUES.sub(r"[\1\2]", data["body"])
        data["body"] += "\n\n" + '\n'.join(
            ("[{i[0]}{i[1]}]: " +
             "https://github.com/{repo}/issues/{i[1]}").format(repo=repo, i=i)
            if len(i) == 2 else
            ("[{i[0]}{i[1]}{i[2]}]: " +
             "https://github.com/{i[0]}/issues/{i[2]}").format(i=i)
            for i in issues)
    assets = assets.lower()
    if assets == "ext":
        log.debug("ext: also doubling list indentation")
        data["body"] = RE_BULLET.sub(r"\1\1\2", data["body"])
    if assets != 'none':
        assets = "|".join([
            "[{name}]({browser_download_url})".format(
                **(filter_asset(i) if assets == 'ext' else i))
            for i in sorted(data["assets"], key=lambda i:i["name"])])
        data["assets"] = assets + "\n\n" if assets else ""
    else:
        data["assets"] = ""
    data["published_at"] = data["published_at"][:10]

    return ("\n## [{tag_name}]({html_url})"
            " <small><small>({published_at})</small></small>"
            "\n{assets}\n{body}").format(**data)


def run(args):
    eg_link = args.url or \
        "https://api.github.com/repos/{REPO}/releases?page="

    login = args.login or getenv("GITHUB_API_TOKEN")
    log.debug("url:" + eg_link)

    eg_link = eg_link.format(REPO=args.repo)
    repo_w = RE_NW.sub('_', args.repo)
    eg_out = args.output or repo_w + ".md"
    log.info("output:" + eg_out)

    data = []
    page = 1
    with tqdm(desc="Querying GitHub API", unit=" pages") as t:
        with tqdm(unit=" releases") as r:
            while True:
                new = json.loads(urlread_auth(eg_link + str(page), login))
                if not new:
                    break
                data.extend(filter_release(new))
                r.update(len(new))
                page += 1
                t.update()
    tqdm.write("")

    data = sorted(data, key=lambda i: i["published_at"], reverse=True)
    log.debug(data)
    with open(eg_out, "w") as fd:
        fd.write("# [{repo}](https://github.com/{repo}) Releases\n".format(
            repo=args.repo))
        for i in data:
            fd.write(format_release(i, args.repo, args.downloads) + "\n")

    log.info("total:%d" % len(data))


def main():
    args = argopt(__doc__).parse_args()
    logging.basicConfig(
        level=getattr(logging, args.log, logging.INFO),
        format="%(levelname)s:%(module)s:%(lineno)d:%(message)s")
    log.debug(args)
    return run(args) or 0


if __name__ == "__main__":
    main()
