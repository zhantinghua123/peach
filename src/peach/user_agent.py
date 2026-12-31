"""对外请求使用同一份标准桌面 Chrome User-Agent。

与用户这台机器上的 Chrome 保持一致，不只是为了像浏览器：Cloudflare 验证后发下的 `cf_clearance`
绑着解题那台浏览器的 UA，FC2PPV-DB 与 JAVten 这两个来源带着用户贴的 Cookie 请求时，UA 必须是同一个
（ADR-0060）。Chrome 大版本升了就改这里，全部对外请求一起换。

例外有两处：JavDB 接口改用 App 签名时的 `JAVDB_APP_USER_AGENT`（UA 随签名材料走，ADR-0148），以及 JavDB
网页的 `curl_cffi` 指纹会话用的 `JAVDB_CURL_USER_AGENT`（UA 大版本与 `impersonate` 目标保持一致）。
"""

# Chrome 153，2026-09-24 按用户 Chrome 的 `chrome://version` 核对；采用标准缩减版本格式。
USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/153.0.0.0 Safari/537.36")
JAVDB_APP_USER_AGENT = "Dart/3.5 (dart:io)"
# 与 `scraping_access.JAVDB_IMPERSONATE`（chrome151）配套：Chrome 151 标准缩减 UA，与 libcurl 原生指纹头一致。
# 用户从别的 Chrome 版本拿到的 `cf_clearance` 绑原浏览器 UA，贴给本指纹会话不保证过验证，验证失败按来源冷却如实上报。
JAVDB_CURL_USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                         "(KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36")
AI_USER_AGENT = "Peach"
