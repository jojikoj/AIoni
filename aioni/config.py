"""AIの鬼 グローバル設定。

サイト全体のメタ情報・データソース・言語設定を一元管理する。
運用中に外部AI APIを一切叩かない設計（収集はすべて無料の公開API/RSS）。
"""
from __future__ import annotations

import os
from pathlib import Path

# --- パス ---------------------------------------------------------------
ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
CONTENT_DIR = ROOT / "content"
ARTICLES_DIR = CONTENT_DIR / "articles"
TEMPLATES_DIR = Path(__file__).resolve().parent / "templates"
STATIC_DIR = ROOT / "static"
DIST_DIR = ROOT / "dist"

# --- サイト情報 ---------------------------------------------------------
SITE_NAME = "AIの鬼"
SITE_TAGLINE = {
    "ja": "AI実践・実測ラボ",
}

# 英字表記。JSON-LD の alternateName に出し、同名の別アカウントと
# 区別できる手がかりを検索エンジン／AIに渡す。
SITE_NAME_ALT = ["AIoni", "AI-ONI"]

# トップページの完全な <title>。
# 2026-07-30: 指名検索「AIの鬼」で自サイトが平均6.2位、しかも下層の
# /naka/（2.6位）がトップページ（7.2位）に勝っていた。原因の一つが
# 「AIニュース・研究動向 · AIの鬼」というブランド名が末尾のタイトル。
# 同名の先行アカウント（AIイラスト作家「AIの鬼」）が名前を占有しているため、
# ブランド名を先頭に置き、業種語と運営会社まで入れて識別性を上げる。
HOME_TITLE = "AIの鬼 | 中小企業のAI実践・実測ラボ（株式会社TOE）"

# ヒーロー帯でコピーの上に出すブランド行。h1 の中に入れる。
# 2026-08-02: ブランド名「AIの鬼」の表示は指示により削除（背景画像に鬼が
# 描かれており、文字で重ねると同じことを二度言う）。業種語の
# HERO_BRAND_SUB は h1 に残すので、指名検索の手がかりは h1 内に残る。
# 空文字にするとテンプレート側でブランド行の文字を出さない。
HERO_BRAND = ""
HERO_BRAND_SUB = "中小企業のAI実践・実測ラボ"

# 公式アカウント。JSON-LD の sameAs に出す。
# **実在を確認したものだけ載せる**（存在しないURLを sameAs に入れると
# エンティティの紐づけがかえって壊れる）。
# 2026-07-30 確認: note「AIの鬼　ジョー」= note.com/jojinja（HTTP 200）
SITE_SAME_AS = [
    "https://gtoe.info/",
    "https://note.com/jojinja",
]
SITE_DESCRIPTION = {
    "ja": "株式会社TOEが自社の業務でAIを動かした記録と、ChatGPT・Perplexity・AI Overviews を"
          "実際に測った結果を公開する、中小企業のためのAI実践・実測ラボ。"
          "うまくいった話も失敗も、数字のまま。最新の研究・調査は中小企業向けに読み解き、"
          "国内外のニュースも選別して届けます。経営者・情報システム担当向け。",
}

# トップページの <meta name="description">。
# SITE_DESCRIPTION は JSON-LD・OGP で使う正式な紹介文で197字あり、
# 検索結果では途中で切れて「…最新の研究・調査は中小」で終わっていた。
# Google が表示するのは概ね全角60〜70字なので、その中で
# 「誰が」「何を」「どう違うか」を言い切る。
HOME_META_DESCRIPTION = {
    "ja": "中小企業がAIを入れると実際どうなるか。株式会社TOEが自社で動かした"
          "処理件数・所要時間・失敗を、実ログの数字のまま公開しています。",
}

# --- アクセス解析 -------------------------------------------------------
# GA4 の測定ID（G-XXXXXXXXXX）。空のままなら計測タグを出力しない。
# 環境変数 GA4_ID でも上書きできる（本番だけ計測する場合に使う）。
# 値を入れてビルドすれば、全ページの <head> に gtag が入る。
# 2026-07-19 設定。GA4プロパティ「AIの鬼」のウェブストリーム。
# 環境変数 GA4_ID があればそちらが優先（検証用に空にして計測を止められる）。
# cron には環境変数が渡らないため、既定値をここに直接持たせる。
GA4_MEASUREMENT_ID = os.environ.get("GA4_ID", "G-SNQPGVMWWW")

# ヒーロー帯のコピー（2026-07-19 決定）。
# 「鬼」を擬人化した編集者として置き、読者の状態（情報が多すぎて追えない）から入る。
# 主張を述べるのではなく、このサイトが何をしているかを言う。
# 1要素ずつ改行して表示する。テンプレート側で <br> を組むので、
# ここに HTML を書かない（自動エスケープされるため）。
HERO_COPY = [
    "これがAIのリアル",
    "鬼の仕事、隠さず報告",
]
# 2026-11-29: 「Claude・ChatGPT・Grok・Perplexity・AI Overviews 等を実際に測った数字」と書いていたが、
# 公開中の記事58本に Grok を扱った記事は0本、AI検索の実測記事（ai-search-measurement）も
# 「実際に測定できたのはPerplexityだけ」「ChatGPT・AI Overviews は未測定」と書いている。
# 測っていない名前を並べない。
HERO_SUB = ("自社の業務でAIを実際に動かして測った数字。"
            "成果も失敗も、そのまま出す。")
# スマホ幅（720px以下）だけ差し替えるサブコピー。
# PC版はAI名を5つ並べるため縦3行になり、背景の鬼の顔と重なって読みにくい。
# 幅が狭いときは固有名を落とし、言いたいこと（実際に使った・隠さない）だけ残す。
HERO_SUB_SP = "AIを実際に使って、成果も失敗も、そのままのリアル情報をお届け。"
# 独自ドメイン。dist/CNAME に書き出され、GitHub Pages がこのドメインで配信する。
# 空文字にすると CNAME を出力しない（github.io のURLで公開）。
# 2026-07-19 取得（ムームードメイン）。ムームーDNSのカスタム設定で
# GitHub Pages の A 4件 ＋ www CNAME を登録済み。
SITE_DOMAIN = "ai-oni.com"

# 公開URL。デプロイ時に環境変数 SITE_BASE_URL で上書き可。
SITE_BASE_URL = "https://ai-oni.com"

# --- AI可視性チェッカー -------------------------------------------------
# ai-oni.com は GitHub Pages（静的）なのでサーバー処理を持てない。
# 会社名からGeminiで実測するAPIは別ホスト（Vercel）に置き、フロントから
# 別オリジンで叩く。ここに実体URLを一元管理し、テンプレへ渡す。
#
# ⚠ home.html は以前この値を相対 '/api/diagnose' で直書きしており、
#   GitHub Pages 側（サーバー無し）を叩いて常に失敗していた。必ず絶対URLにする。
#   Vercel を再デプロイして本番URLが変わったら、ここ（または環境変数）を直す。
# Vercelプロジェクト a-ioni（team: jojis-projects-6b19e3b5）の本番エイリアス。
DIAGNOSE_ENDPOINT = os.environ.get(
    "DIAGNOSE_ENDPOINT",
    "https://a-ioni-rho.vercel.app/api/diagnose",
)

# Cloudflare Turnstile のサイトキー（公開してよい方＝フロントに出す）。
# 空のあいだはウィジェットを出さず、素通しでチェッカーを動かす（＝現状）。
# 値を入れてビルドすると、送信前に Turnstile 認証を挟む。
# 対になる秘密鍵 TURNSTILE_SECRET は Vercel 側の環境変数に置き、
# api/diagnose.py が siteverify で検証する（フロントには絶対出さない）。
TURNSTILE_SITE_KEY = os.environ.get("TURNSTILE_SITE_KEY", "")

# --- 問い合わせ ---------------------------------------------------------
# 静的サイトのためサーバー側フォーム処理を持てない。
# mailto: で件名・本文を事前入力し、送信の手間を最小化する。
# 問い合わせはフォーム(GAS)で受けるため、サイト上にアドレスを出さない。
# 出すとスパム収集ボットに拾われ、迷惑メールが増える。
# 内部処理でも使わない（宛先はGAS側の NOTIFY_TO で管理する）。
CONTACT_EMAIL = ""

# Googleフォームの埋め込みURL。
# 設定すると問い合わせページにフォームを埋め込む。
# 空のあいだは、メーラーを開く自前フォームにフォールバックする。
# 取得方法: Googleフォーム編集画面 → 送信 → < > タブ → src="..." の中身
GOOGLE_FORM_URL = ""

# フォーム送信先。FormSubmit を使うと、アカウント登録もAPIキーも不要で
# 静的サイトのままフォーム送信を受け取れる。
# 初回送信時に CONTACT_EMAIL 宛へ有効化リンクが届き、一度クリックすれば以降は直接届く。
# 空にすると mailto フォールバック（訪問者のメーラーが開く）に戻る。
# コンテンツ部 共通GAS（全メディアの問い合わせを1つのデプロイで受ける）。
# 第三者サービスを経由せず、自社のGoogleアカウント内で完結する。
# 実体: claude_AIR/TOEcompany/コンテンツ部/共通/gas/受付.gs
# 2026-07-19 修正: 別デプロイのURLを指していたため、共通GASの本番URLへ統一。
# 共通GAS = コンテンツ部/共通/gas/受付.gs（バージョン2・アクセス「全員」）
FORM_ENDPOINT = "https://script.google.com/macros/s/AKfycbxRrZrhqiFlm3g0EcJl2pBVFowFrOMglLSWw_9FvalF532vj6xBTtnVALDQOcM2jl5NRg/exec"
GOOGLE_FORM_HEIGHT = 1200
COMPANY_NAME = "株式会社TOE"
COMPANY_URL = "https://gtoe.info/"

# 運営会社ページに載せる情報。
# メディアの信頼性（E-E-A-T）は「誰が運営しているか」が明確なほど高く評価される。
# 連絡先は載せない — 問い合わせはフォームで受けるため。
COMPANY_PROFILE = [
    ("社号", "株式会社TOE（ティーオーイー）"),
    ("代表取締役社長", "小嶋 譲司"),
    ("福岡本社", "〒810-0004 福岡県福岡市中央区渡辺通1丁目9-3 1丁目ビル203号"),
    ("東京オフィス", "〒114-0001 東京都北区東十条1丁目12-7 303号"),
    ("大阪出張所", "〒537-0012 大阪市東成区大今里2丁目9-5-615"),
    ("事業内容", "Web制作／AI開発"),
    ("公式サイト", "https://gtoe.info/"),
]

# 日本語のみ。読者は国内の経営者・情シスで、英語版を出す必要がない。
# （UchUchU は宇宙産業が国際市場のため ja/en 二言語だった）
# --- トップの実績表示 ---------------------------------------------------
# 「本当にAIを使っている会社だ」と伝えるための数字。
# **実際に確認できる事実だけを使う。** 盛った数字を1つ入れた時点で、
# 実践記録全体の信頼が消える。
#
# 根拠:
#   27本  … crontab -l と orchestrator/jobs.yaml の実カウント
#   8:00  … cron の `0 8 * * 1-5`（当初 7:47 としていたが実設定は 8:00）
#   2媒体 … UchUchU（uchuchu.tech）／補助金の鬼（hojokin.website）
#   0円   … 収集=無料RSS、翻訳/要約=ローカルCLI、配信=GitHub Pages
PROOF_STATS = [
    {"n": "27", "label": "AIで自動化した社内業務"},
    {"n": "毎朝8:00", "label": "AI秘書が自動でブリーフィング"},
    {"n": "2媒体", "label": "収集・生成・配信を無人で運用"},
    {"n": "0円", "label": "運用中のAI API課金"},
]


# --- 記事カテゴリ -------------------------------------------------------
# 自社記事（content/articles/*.md）の分類。フロントマターの tag と対応する。
#
# 集約ニュースではなく、この自社記事群がサイトの主役。
# 「ニュースが多いサイト」ではなく「本当にAIを使っている会社」と伝わることを優先する。
ARTICLE_CATEGORIES = [
    {
        "id": "jissen",
        "tag": "AI実践室",
        "name": "AI実践室",
        "desc": "TOEが自社の業務でAIをどう動かしているかの一次記録。処理件数・所要時間・失敗件数をそのまま載せる。",
        "eyebrow": "実践",
    },
    # AEO対策室（旧「AI検索観測所」の後継）
    #
    # 2026-08-13 の整理。「AI検索観測所」と「AI解体新書」は読者から見て
    # 中身の差が分からなかった（どちらも“解説が並んでいる”ように見える）。
    # コーナーとしては解体新書に一本化し、AI検索まわりの記事は
    # 「測った結果」も「どうすればいいか」も、この AEO対策室 に集約する。
    # 名前を「観測所」から「対策室」に変えたのは、読者が知りたいのが
    # 観測結果そのものではなく、自社が何をすればいいかだったため。
    {
        "id": "aeo",
        "tag": "AEO対策室",
        "name": "AEO対策室",
        "desc": "ChatGPT・Perplexity・Google AI Overviews に自社を見つけさせ、正しく説明させるための実務。手順・判断基準と、自社サイトで実際に測った数字を置く。効果が測れていないことは「測れていない」と書く。",
        "eyebrow": "対策",
    },
    {
        "id": "shippai",
        "tag": "失敗の鬼",
        "name": "失敗の鬼",
        "desc": "AI導入・自動化で実際に起きた失敗。うまくいかなかったことも公開する。",
        "eyebrow": "失敗",
    },
    {
        "id": "shigoto",
        "tag": "AI仕事術",
        "name": "AI仕事術",
        "desc": "中小企業がAIを実務に入れるための実践ガイド。最初の一歩・費用・ツール選び。",
        "eyebrow": "実務",
    },
    # AI解体新書（外部の研究・調査の読み解き、211本）は 2026-11-01 にサイトから外した。
    # 下の RETIRED_TAGS を参照。コーナーの入口 /kaisetsu/ は REDIRECTS で /articles/ へ。
    {
        "id": "weekly",
        "tag": "今週のAI",
        "name": "今週のAI",
        "desc": "集めた大量のニュースから、中小企業が知る必要のあるものだけを選ぶ。",
        "eyebrow": "選別",
    },
    {
        "id": "naka",
        "tag": "中の鬼",
        "name": "中の鬼",
        "desc": "AIと毎日殴り合っている中の人の雑記。数えてみたら妙だった話や、機械に敬語で頼む夜の記録。実測まじりのユーモア。",
        "eyebrow": "中身",
    },
]

CATEGORY_BY_TAG = {c["tag"]: c for c in ARTICLE_CATEGORIES}

# --- サイトの縮小（2026-11-01） ------------------------------------------
# Google の検索表示は 8/14〜16 にサイト単位で落ち（週 745→45）、ニュース個別を
# 全件 noindex にした 9/13 以降も戻らなかった（10月は 28日で表示 72・クリック 3、
# 指名「aiの鬼」85位、トップページの最終クロール 9/17）。記事 336 本のうち 211 本が
# 外部資料の読み解き（AI解体新書）で、07-19〜20 の2日で 160 本（うち解体新書 128 本）を
# 一括投入している。Bing は同じ中身で指名 2〜3 位＝中身を読めないのではなく、
# Google が「大量生成サイト」と評価していると見る方が数字に合う。
# 手当ては、Google が見るサイトを、実際に読まれた記事と当社の出来事だけにすること。
#
#   RETIRED_TAGS    … この tag の記事はビルドしない（URL は 404 になる）。
#                     md と Neon の行は残すので、戻すときは集合を空にするだけ。
#   RETIRED_SLUGS   … 個別に外す記事（data/retired_slugs.txt）。基準はファイルの先頭に書いてある。
#   NEWS_DETAIL_PAGES … False なら /news/<slug>/（6,850 枚、全件 noindex 済）を作らない。
#                     一覧のタイルは配信元の記事へ直接リンクする。
#   PAPERS_NOINDEX  … True なら /papers/ 配下（一覧・個別とも）を noindex にし sitemap から外す。
#                     90日で表示 202・クリック 0、拾っているのは英語の論文題名だけだった。
#
# 判定は 2026-12-01。指名「aiの鬼」の順位とトップページの最終クロール日で見て、
# 戻っていなければドメインを替える（運用/レポート/2026-11-01_AIの鬼_縮小.md）。
RETIRED_TAGS = {"AI解体新書"}


def _slug_lines(name: str) -> set[str]:
    path = DATA_DIR / name
    if not path.exists():
        return set()
    return {l.strip() for l in path.read_text(encoding="utf-8").splitlines()
            if l.strip() and not l.startswith("#")}


RETIRED_SLUGS = _slug_lines("retired_slugs.txt")

# Google にだけ見せない記事（2026-11-29）。<meta name="googlebot" content="noindex, follow"> を付け、
# sitemap から外す。ページ・署名・Bing はそのまま。基準はファイルの先頭に書いてある。
GOOGLE_NOINDEX_SLUGS = _slug_lines("google_noindex_slugs.txt")

# --- ai-oni.jp への引っ越し（2026-12-14） ---------------------------------------
# AIの鬼は ai-oni.jp で作り直した（中身は作業記録で確かめられた実話の記事だけ）。
# このサイトは消さずに Bing 用に置く。リダイレクトはしない（旧ドメインの評価を新へ持ち込まない）。
#   MOVED_SLUGS        … ai-oni.jp に移した記事（data/moved_to_jp.txt）。全検索で noindex, nofollow にし、
#                        記事の頭に移転先の案内を出す。sitemap からも外す（同じ記事が2か所で索引されないように）。
#   GOOGLE_NOINDEX_ALL … ほかの全ページを Google にだけ見せない（googlebot noindex）。Bing などはそのまま。
# 事実と合わなかった記事は data/retired_slugs.txt に足して 404 にした（12/14 の点検）。
MOVED_SLUGS = _slug_lines("moved_to_jp.txt")
MOVED_BASE = "https://ai-oni.jp"
GOOGLE_NOINDEX_ALL = True

# --- 記事の署名（2026-11-01 小嶋さん指示） ------------------------------------
# 全記事の署名は「中島高次」（運営者＝株式会社TOE代表のペンネーム）。
# front matter の author（既存は「AIの鬼 編集部」）はビルド時にこれで上書きする。
# md と Neon を 336 本書き換えなくて済み、生成ツールが古い署名を書いても本番は揃う。
ARTICLE_AUTHOR = "中島高次"
NEWS_DETAIL_PAGES = False
PAPERS_NOINDEX = True

# --- コーナー入口のハブ化（2026-09-22） -----------------------------------
# 実測（2026-07-20〜29、2026-08-13）で最も効率がよかったのはコーナーの入口
# （/naka/ 2.3位・CTR27%、/shippai/ 8.4位・CTR16.7%）で、記事個別ではない。
# 一方で入口ページは記事カードが並ぶだけで、「何が読めるか」「どこから読むか」を
# 書いていなかった。入口に「読み方」と「まず読む10本」を固定で置く。
#
# featured は GA4（直近70日のPV。2026-09-22 実測）で実際に読まれた順。
# 足りない分は build.py が公開日の新しい順で補う。
# 実測が無いコーナー（数字が薄いもの）は、読まれた順と主張しない。
CATEGORY_HUB = {
    "naka": {
        "howto": (
            "中の鬼は、AIと毎日仕事をしている中の人の雑記です。数えてみたら妙だった話、"
            "深夜に機械へ敬語で頼んだ記録、AIに謝られた回数——実測まじりのユーモアで書いています。"
            "読む順番はありません。「まず読む10本」は、直近70日で実際によく読まれた順です。"
        ),
        "featured_label": "よく読まれている10本",
        "featured": [
            "naka-forgiveness", "naka-kuchiguse-ranking", "naka-apology-pro",
            "naka-ai-enlightened", "naka-kuyou-not-dead", "naka-tanomu-kara",
            "naka-token-one-day", "naka-ai-excuses", "naka-hakata-ben",
            "naka-midnight-keigo", "naka-nothing-3am", "naka-why-were-you-made",
        ],
    },
    "jissen": {
        "howto": (
            "AI実践室は、株式会社TOEが自社の業務でAIを動かした一次記録です。処理件数・所要時間・"
            "失敗件数は実ログから取り、推測で数字を作りません。まず全体像がつかめる記事から入り、"
            "次に自社に近い業務（見積・メール返信・議事録・監視）の記事へ進むのが早道です。"
            "うまくいかなかった件は「失敗の鬼」に分けて置いています。"
        ),
        "featured_label": "まず読む10本",
        "featured": ["awa-vivant-hayato", "zero-cost-media", "jissen-mitsumori-agent",
                     "jissen-ai-reply-draft", "toe-keiei-db-auto", "toe-searchconsole-unattended",
                     "toe-media-watchdog", "toe-site-audit-1day"],
    },
    "shippai": {
        "howto": (
            "失敗の鬼は、AI導入と自動化で当社に実際に起きた失敗の記録です。原因・気づくまでの日数・"
            "直し方まで書き、教訓は「あなたの会社がAIを入れるときに何を決めておくか」に落とします。"
            "導入前に読むなら、まず下の10本を通しで見てください。同じ失敗の大半は、"
            "誰が最後に確認するかと、止まったときに誰が気づくかを決めていないことから起きています。"
        ),
        "featured_label": "まず読む10本",
        "featured": ["ai-failure-cases-own", "batch-414-failure", "ai-automation-silent-failure",
                     "toe-automation-stops-silently", "ai-tool-not-adopted", "toe-tool-not-used",
                     "ai-hallucination-check", "toe-ai-output-check", "toe-not-everything-automatable",
                     "fail-vendor-lockin"],
    },
    "aeo": {
        "howto": (
            "AEO対策室は、ChatGPT・Perplexity・Google AI Overviews に自社を見つけさせ、正しく説明させる"
            "ための実務を扱います。他社の説明ではなく、当社サイトで実際に測った数字（表示回数・順位・"
            "AI検索の引用）を根拠にします。効果が測れていないことは「測れていない」と書きます。"
            "まず実測のレポートを読み、そのあと手順の記事へ進んでください。"
        ),
        "featured_label": "まず読む10本",
        "featured": ["ai-search-measurement", "toe-ctr-zero-clicks", "toe-fix-worked-70percent",
                     "aeo-first-90-days", "aeo-self-check-30min", "aeo-kpi-measurement",
                     "aeo-company-profile-page", "aeo-llms-txt-writing", "aeo-wrong-answer-fix",
                     "aeo-zero-click-funnel"],
    },
    "shigoto": {
        # 費用・ツール選びを扱うコーナー。「いくらかかるか」の次に必ず
        # 「制度で軽くできないか」が来るので、ここに補助金の鬼への導線を置く。
        "sister": {
            "heading": "費用を制度で軽くできるかを調べる",
            "desc": ("AI導入の費用を公的な制度で軽くできるかは、当社が運営する補助金メディア"
                     "「補助金の鬼」で調べられます。締切順に並べているので、"
                     "いま間に合う制度から確認できます。"),
            "links": [
                {"url": "https://hojokin.website/deadline",
                 "label": "締切が近い補助金の一覧"},
                {"url": "https://hojokin.website/deadline/tokyo",
                 "label": "東京都の補助金 締切一覧"},
                {"url": "https://hojokin.website/deadline/fukuoka",
                 "label": "福岡県の補助金 締切一覧"},
            ],
        },
        "howto": (
            "AI仕事術は、中小企業がAIを実務に入れるための実践ガイドです。最初の一歩・費用の構造・"
            "ツールの選び方を、当社が実際に払った金額と使った時間で説明します。「AIとは何か」の一般論は"
            "書きません。まず費用と最初の一歩の記事を読み、次に自社の業務に近い記事へ進んでください。"
        ),
        "featured_label": "まず読む10本",
        "featured": ["ai-cost-structure", "ai-life-consultation-3models", "ai-single-char-prompt",
                     "manufacturing-ai-where-to-start", "ai-model-selection", "ai-internal-rules",
                     "ai-effect-measurement", "ai-vendor-selection-criteria", "ai-agent-soumu-measured",
                     "ai-accident-examples-measured"],
    },
    "kaisetsu": {
        # 研修・人材育成・設備投資の解説が集まるコーナー。記事側で
        # 人材開発支援助成金に何度も触れるので、制度そのものはここへ逃がす。
        "sister": {
            "heading": "制度そのものを調べる",
            "desc": ("記事で触れた助成金・補助金の対象や補助率は、"
                     "当社が運営する補助金メディア「補助金の鬼」にまとめています。"),
            "links": [
                {"url": "https://hojokin.website/subsidies/jinzai-kaihatsu",
                 "label": "人材開発支援助成金"},
                {"url": "https://hojokin.website/subsidies/it-dounyu",
                 "label": "IT導入補助金（デジタル化・AI導入補助金）"},
                {"url": "https://hojokin.website/deadline",
                 "label": "締切が近い補助金の一覧"},
            ],
        },
        "howto": (
            "AI解体新書は、AIの研究・調査・企業事例を中小企業の実務の言葉に読み解くコーナーです。"
            "一次資料（論文・調査の原文）に当たり、数字は原文の値を確認して載せます。"
            "調査系の記事から入ると、他の記事の前提が揃います。解説だけで終わらせず、"
            "当社で実際に試した結果は AI実践室に分けています。"
        ),
        "featured_label": "まず読む10本",
        "featured": ["jp-jilpt-256-ai-workplace-worker-survey", "ai-meeting-minutes",
                     "ai-agent-tool-connections-permissions", "rogue-ai-agent-sme-escalation-guardrails",
                     "ai-labs-incident-reporting-sme-oversight"],
    },
    "weekly": {
        "howto": (
            "今週のAIは、毎日集めるニュースから中小企業が知っておくべきものだけを選んだ週次のまとめです。"
            "網羅はしません。「自社の業務に関係があるか」で選び、関係する当社の実測記事があればそこへつなぎます。"
        ),
        "featured_label": "最近の号",
        "featured": [],
    },
}

# --- トップに出す姉妹媒体（2026-09-24） ----------------------------------
# フッターの相互リンクは増やさない（8月の崩落と重なった形なので触らない）。
# ここはトップの本文領域に置く、読者にとって意味のある導線。
# リンク先はトップではなく下層（締切一覧・県別）にする。
# 実測の根拠: 補助金の鬼はAIの鬼からの1本だけが発見経路で、下層へ
# クロールが流れていない（2026-09-24 URL検査API）。
SISTER_MEDIA = {
    "heading": "同じ鬼が作っている媒体",
    "media": [
        {
            "name": "補助金の鬼",
            "host": "hojokin.website",
            "desc": ("全国の補助金・助成金を、国のjGrantsから毎日取り込んで"
                     "締切順に並べているデータベースです。日次の更新にAIは使っていません。"),
            "links": [
                {"url": "https://hojokin.website/deadline",
                 "label": "締切が近い補助金の一覧"},
                {"url": "https://hojokin.website/deadline/tokyo",
                 "label": "東京都の補助金 締切一覧"},
                {"url": "https://hojokin.website/deadline/osaka",
                 "label": "大阪府の補助金 締切一覧"},
            ],
        },
        {
            "name": "UchUchU",
            "host": "uchuchu.tech",
            "desc": "宇宙産業のニュースと企業情報を集めている媒体です。",
            "links": [
                {"url": "https://uchuchu.tech/", "label": "UchUchU を見る"},
            ],
        },
    ],
}


# --- 旧URLの転送先 ------------------------------------------------------
# コーナーを畳んだり名前を変えたときに、旧URLを404にしないための対応表。
# build.py が dist/<旧パス>/index.html に meta refresh の1枚を書き出す。
# 記事個別URL（/articles/<slug>/）は slug を変えない限り動かないので、
# ここに載るのは一覧ページだけ。
REDIRECTS = {
    # 2026-08-13 「AI検索観測所」を畳み、AI検索まわりは AEO対策室 に集約。
    "kansoku/": "aeo/",
    # 2026-11-01 AI解体新書をサイトから外した（RETIRED_TAGS）。入口は記事一覧へ。
    "kaisetsu/": "articles/",
    # 2026-08-20 AI事業者ガイドライン第1.2版の「義務化は不正確」を、同じ論点で
    # 3本書いていた（8/18に2本、8/20に1本）。4本ともGoogleにインデックスされて
    # おらず、同じ検索意図を奪い合っていた。被リンクが3本ある1本に集約し、
    # 8/20版だけが持っていた当社の実測は本命へ移した。
    # 論点の違う「承認フローを置くだけでは足りない」（8/19）はそのまま残す。
    # 2026-11-01 集約先の ai-guidelines-1-2-human-approval-agent も AI解体新書で
    # サイトから外したため、転送先を記事一覧に変えた。
    "articles/ai-guideline-agent-approval-not-obligation/": "articles/",
    "articles/ai-guideline-1-2-obligation-myth/": "articles/",
}
# 2026-11-01 note の記事からリンクされている、外した記事。note は外部からの数少ない経路なので、
# 404 にせず記事一覧へ送る。
REDIRECTS.update({f"articles/{s}/": "articles/" for s in _slug_lines("retired_note_links.txt")})


LANGS = ["ja"]
DEFAULT_LANG = "ja"

# --- データソース -------------------------------------------------------
# RSSニュースソース。lang は原文の言語。英語ソースは日本語版でも表示され、
# 翻訳済み（title_ja）があればそちらを出す（build.py の prepare_news）。
# 個別ソースが落ちても収集全体は継続する（フェイルソフト）。
#
# "topic_filter": True を付けたソースは AI 以外の記事も配信するため、
# AI関連キーワードに一致した記事だけを採用する（sources.py の is_ai_related）。
#
# 2026-07-19 に全件生存確認済み。Ledge.ai と Anthropic 公式は RSS が無く不採用。
#
# "retired": True のソースは新しく収集しない（collect_all.py が飛ばす）。
# 収集済みの記事と個別ページは残すので、404 は出ない。
NEWS_SOURCES = [
    # --- 日本語ソース（実務向け・主軸）---
    # 読者は国内の経営者・情シス。日本語オリジナル記事の比率を重視する。
    {"id": "itmedia_ai", "name": "ITmedia AI+", "lang": "ja",
     "url": "https://rss.itmedia.co.jp/rss/2.0/aiplus.xml", "type": "rss"},
    {"id": "ainow", "name": "AINOW", "lang": "ja",
     "url": "https://ainow.ai/feed/", "type": "rss"},
    # Zenn / Qiita は 2026-09-13 に収集を止めた。個人が書いた技術記事を当社が
    # 要約し直して載せる形で、sitemap に載っていたニュース個別2,156本のうち
    # 1,232本（57%）がこの2つだった。量産ページの大半を占め（build.py の
    # ニュース noindex の経緯参照）、書き手から見ても自分の記事の焼き直しが
    # 他社サイトに並ぶだけなので、載せ続ける理由が無い。
    {"id": "zenn_ai", "name": "Zenn AI", "lang": "ja",
     "url": "https://zenn.dev/topics/ai/feed", "type": "rss", "retired": True},
    {"id": "qiita_ai", "name": "Qiita AI", "lang": "ja",
     "url": "https://qiita.com/tags/ai/feed", "type": "rss", "retired": True},
    # 総合IT系（AI関連記事のみ採用）
    {"id": "publickey", "name": "Publickey", "lang": "ja",
     "url": "https://www.publickey1.jp/atom.xml", "type": "rss", "topic_filter": True},
    {"id": "ascii", "name": "ASCII.jp", "lang": "ja",
     "url": "https://ascii.jp/rss.xml", "type": "rss", "topic_filter": True},

    # --- 英語ソース（開発元の一次情報）---
    {"id": "openai", "name": "OpenAI", "lang": "en",
     "url": "https://openai.com/news/rss.xml", "type": "rss"},
    {"id": "deepmind", "name": "Google DeepMind", "lang": "en",
     "url": "https://deepmind.google/blog/rss.xml", "type": "rss"},
    {"id": "googleai", "name": "Google AI", "lang": "en",
     "url": "https://blog.google/technology/ai/rss/", "type": "rss"},
    {"id": "huggingface", "name": "Hugging Face", "lang": "en",
     "url": "https://huggingface.co/blog/feed.xml", "type": "rss"},

    # --- 英語ソース（専門メディア）---
    {"id": "mit_tr", "name": "MIT Technology Review", "lang": "en",
     "url": "https://www.technologyreview.com/topic/artificial-intelligence/feed",
     "type": "rss"},
    {"id": "techcrunch_ai", "name": "TechCrunch AI", "lang": "en",
     "url": "https://techcrunch.com/category/artificial-intelligence/feed/", "type": "rss"},
    {"id": "verge_ai", "name": "The Verge AI", "lang": "en",
     "url": "https://www.theverge.com/rss/ai-artificial-intelligence/index.xml",
     "type": "rss"},
    {"id": "venturebeat_ai", "name": "VentureBeat AI", "lang": "en",
     "url": "https://venturebeat.com/category/ai/feed/", "type": "rss"},
    {"id": "arstechnica_ai", "name": "Ars Technica AI", "lang": "en",
     "url": "https://arstechnica.com/ai/feed/", "type": "rss"},
]

# 論文（arXiv）— AI関連カテゴリ（人工知能・自然言語処理・機械学習・画像認識）
ARXIV_QUERY_URL = (
    "http://export.arxiv.org/api/query?"
    "search_query=cat:cs.AI+OR+cat:cs.CL+OR+cat:cs.LG+OR+cat:cs.CV"
    "&sortBy=submittedDate&sortOrder=descending&max_results=250"
)

# 保持する最大件数（アーカイブ蓄積の上限）
#
# ⚠️ NEWS_LIMIT は「個別ページが存在し続けるか」を直接決める値であって、
#    単なるデータ量の設定ではない。上限を超えた記事は news.json から
#    押し出され、次のビルドで /news/<slug>/ ごと消える。
#
#    2026-08-01 実測: 600 にしていたため、検索表示のあった237ページのうち
#    96ページ（表示の32%）が404だった。「kimi k3 使い方」で掲載順位2位・
#    表示22回のページも含まれる。Google がインデックスするのは公開の
#    2〜4週間後なので、1日30件収集×600件上限＝保持20日では
#    「検索結果に載った頃には消えている」状態が常に起き続ける。
#
#    3000 は 1日30件で約100日分。インデックス到達までの遅延に対して
#    十分な余裕があり、ビルド対象ページ数も現実的な範囲に収まる。
NEWS_LIMIT = 3000
PAPERS_LIMIT = 250

# 一覧ページ（/news/ とそのページ送り）に載せる件数。
# 個別ページは保持している全件を作るが、一覧まで全件に伸ばすと
# ページ送りが100ページを超え、クロールが一覧の断片に食われる。
# 一覧は「最近の流れを見る」ためのものなので直近分で足りる。
NEWS_LIST_LIMIT = 600

# 1回の収集で新しく翻訳する英語記事の上限。
#
# 上限を設けずに全未訳を回すと、2000件で1〜2時間かかる。途中で打ち切られると
# その回の成果ごと失われ、翌日も同じところからやり直しになる
# （2026-08-01 実測: 英語2272件中181件=7%で止まっていた）。
# 毎回この件数ずつ確実に前へ進める方が、結果として早く埋まる。
#
# items は新しい順なので、先頭から訳せば一覧に出る分から日本語になる。
TRANSLATE_PER_RUN = 80

# 一覧ページの1ページあたり表示件数
PAGE_SIZE = 30

# ネットワーク
HTTP_TIMEOUT = 25
USER_AGENT = "AIoni/1.0 (+https://github.com/; AI news aggregator)"
