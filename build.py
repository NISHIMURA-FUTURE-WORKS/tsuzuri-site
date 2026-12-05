#!/usr/bin/env python3
"""綴り（家計簿）の公開サイト（GitHub Pages）を作る。Canvearth のサイト（NISHIMURA-FUTURE-WORKS/canvearth-site）と同じ作り。
お問い合わせフォームの URL は FORM_URL の1か所だけ。空のあいだは「準備中」と表示する。
文を直したら python3 build.py を実行し、できた HTML もコミットする。"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
FORM_URL = ""
ENACTED = "2026年12月5日"
APP = "綴り"
OWNER = "西村未来製作所"

# 帳面のしるし: 伝票と左の綴じ目
MARK = '''<svg class="brand-mark" viewBox="0 0 32 32" aria-hidden="true" focusable="false">
  <rect x="5" y="4" width="22" height="24" rx="2" fill="#FFFFFF" stroke="#1D1B18" stroke-opacity="0.25"/>
  <line x1="9.5" y1="7" x2="9.5" y2="25" stroke="#1D1B18" stroke-opacity="0.45" stroke-width="1.2" stroke-dasharray="1.6 2"/>
  <line x1="13" y1="11" x2="23" y2="11" stroke="#1D1B18" stroke-width="1.4" stroke-linecap="round"/>
  <line x1="13" y1="16" x2="21" y2="16" stroke="#1D1B18" stroke-opacity="0.55" stroke-width="1.4" stroke-linecap="round"/>
  <line x1="13" y1="21" x2="23" y2="21" stroke="#2A4F8F" stroke-width="1.4" stroke-linecap="round"/>
</svg>'''

NAV = [("", "トップ"), ("privacy/", "プライバシーポリシー"), ("support/", "サポート"), ("contact/", "お問い合わせ")]

def page(depth, title, lead, body, current, description):
    up = "../" * depth
    links = "\n      ".join(
        f'<a href="{up}{h}"{" aria-current=\"page\"" if h == current else ""}>{t}</a>' for h, t in NAV)
    full_title = APP if title == APP else f"{title} | {APP}"
    return f'''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'self'; img-src 'self'; base-uri 'none'; form-action 'none'">
<meta name="referrer" content="no-referrer">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#F6F3EC" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#151412" media="(prefers-color-scheme: dark)">
<meta name="description" content="{description}">
<title>{full_title}</title>
<link rel="stylesheet" href="{up}assets/site.css">
</head>
<body>
<a class="skip-link" href="#main">本文へ移動</a>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{up}">
      {MARK}
      <span>{APP}</span>
    </a>
    <div class="cover">
      <h1 class="page-title">{title}</h1>
      <p class="page-lead">{lead}</p>
    </div>
  </div>
</header>
<main id="main">
  <div class="wrap">
{body}
  </div>
</main>
<footer class="site-footer">
  <div class="wrap">
    <nav aria-label="サイト内のリンク">
      {links}
    </nav>
    <p>&copy; 2026 {OWNER}</p>
  </div>
</footer>
</body>
</html>
'''

PRIVACY = f'''  <p class="small">制定日：{ENACTED}</p>
  <section class="summary" aria-labelledby="summary-title">
    <h2 id="summary-title">要点</h2>
    <ul>
      <li>家計のデータ（取引・カテゴリ・設定）は、<strong>お使いの iPhone の中だけ</strong>に保存します。</li>
      <li>開発者のサーバーはありません。家計のデータを開発者や第三者に送ることはありません。アカウントの登録もありません。</li>
      <li>プレミアムの購入の手続きは <strong>Apple</strong> が行います。開発者が支払いの情報を受け取ることはありません。</li>
      <li>広告、解析（利用状況の計測）、トラッキングは使っていません。</li>
    </ul>
  </section>
  <p>{OWNER}（以下「開発者」）は、iOS アプリ「{APP}」（以下「本アプリ」）で扱う情報について、以下のとおり定めます。</p>
  <nav class="toc" aria-labelledby="toc-title">
    <p id="toc-title">目次</p>
    <ol>
      <li><a href="#data">本アプリが扱う情報と保存場所</a></li>
      <li><a href="#no-collection">外部への送信・広告・解析・トラッキング</a></li>
      <li><a href="#purchase">プレミアムの購入</a></li>
      <li><a href="#lock">Face ID などのロック</a></li>
      <li><a href="#csv">CSV の書き出し</a></li>
      <li><a href="#crash">クラッシュの情報</a></li>
      <li><a href="#delete">データの削除</a></li>
      <li><a href="#inquiry">お問い合わせで受け取る情報</a></li>
      <li><a href="#children">お子さまの利用</a></li>
      <li><a href="#changes">このポリシーの変更</a></li>
      <li><a href="#contact">お問い合わせ先</a></li>
    </ol>
  </nav>
  <section aria-labelledby="data">
    <h2 id="data">1. 本アプリが扱う情報と保存場所</h2>
    <p>本アプリは、次の情報をお使いの iPhone の中に保存します。</p>
    <div class="table-wrap">
      <table>
        <thead><tr><th scope="col">情報</th><th scope="col">内容</th></tr></thead>
        <tbody>
          <tr><th scope="row">取引</th><td>日付、支出か収入か、金額、カテゴリ、支払方法、メモ</td></tr>
          <tr><th scope="row">カテゴリ</th><td>カテゴリの名前と並び順</td></tr>
          <tr><th scope="row">設定</th><td>月の開始日、集計月の名前、月の予算、記録の初期値、記録の音、ロックのオン・オフ など</td></tr>
        </tbody>
      </table>
    </div>
    <ul>
      <li><strong>保存場所</strong>：iPhone の中の、本アプリだけが使える保存場所です。iPhone がロックされている間は、iOS のデータ保護で暗号化されます。</li>
      <li><strong>iCloud での同期</strong>：ほかの端末と同期する機能はありません。</li>
      <li><strong>iPhone のバックアップ</strong>：iPhone 本体のバックアップ（iCloud バックアップやパソコンへのバックアップ）を使っている場合、本アプリのデータもバックアップに含まれます。開発者がその内容を見ることはできません。</li>
      <li>本アプリを削除すると、iPhone の中のデータも消えます。</li>
    </ul>
  </section>
  <section aria-labelledby="no-collection">
    <h2 id="no-collection">2. 外部への送信・広告・解析・トラッキング</h2>
    <ul>
      <li>本アプリは、家計のデータを開発者のサーバーや第三者に送りません（開発者はサーバーを持っていません）。</li>
      <li>本アプリがインターネットにつなぐのは、3. の購入の手続きと、このサイトのページを開くときだけです。</li>
      <li>広告、解析ツール、トラッキングのための仕組み（他社の SDK を含む）は組み込んでいません。広告識別子（IDFA）も使いません。位置情報、連絡先、写真も使いません。</li>
      <li>本アプリの動作記録（ログ）は iPhone の中だけに残り、金額やメモなどの明細は記録しません。</li>
    </ul>
  </section>
  <section aria-labelledby="purchase">
    <h2 id="purchase">3. プレミアムの購入</h2>
    <ul>
      <li>プレミアム（買い切り）の購入と購入の復元は、App Store のアプリ内課金で行います。支払いの手続きと支払いの情報の管理は Apple が行い、開発者はクレジットカードなどの情報を受け取りません。</li>
      <li>購入済みかどうかは、本アプリが iPhone の中で Apple の仕組みを使って確かめます。</li>
      <li>Apple による情報の取り扱いは、Apple のプライバシーポリシーをご覧ください。</li>
    </ul>
  </section>
  <section aria-labelledby="lock">
    <h2 id="lock">4. Face ID などのロック</h2>
    <p>ロックをオンにすると、本アプリを開くときに Face ID・Touch ID・パスコードで確かめます。確かめる処理は iOS が行い、本アプリが受け取るのは「確かめられたかどうか」だけです。顔や指紋の情報を本アプリや開発者が受け取ることはありません。</p>
  </section>
  <section aria-labelledby="csv">
    <h2 id="csv">5. CSV の書き出し</h2>
    <p>「CSVで書き出す」を使うと、すべての取引を CSV ファイルにして、iOS の共有機能で渡せます。渡す先（「ファイル」への保存、AirDrop、メールなど）はお客さまが選びます。書き出したファイルは、渡した先のアプリやサービスの扱いに従います。</p>
  </section>
  <section aria-labelledby="crash">
    <h2 id="crash">6. クラッシュの情報</h2>
    <p>iPhone の 設定 › プライバシーとセキュリティ › 解析と改善 で「App デベロッパと共有」をオンにしている場合、本アプリが強制終了したときの情報が、Apple を通じて開発者に提供されることがあります。この情報に家計の明細は含まれません。開発者は不具合を直すためだけに使います。</p>
  </section>
  <section aria-labelledby="delete">
    <h2 id="delete">7. データの削除</h2>
    <ul>
      <li>取引は1件ずつ削除できます。カテゴリも削除できます。</li>
      <li>本アプリを iPhone から削除すると、本アプリのデータはすべて消えます。元には戻せません。</li>
      <li>開発者はお客さまのデータを持っていないため、開発者の側で削除するデータはありません。</li>
    </ul>
  </section>
  <section aria-labelledby="inquiry">
    <h2 id="inquiry">8. お問い合わせで受け取る情報</h2>
    <p>お問い合わせは、ウェブのフォーム（Google フォーム）で受け付けます。入力されたメールアドレスとお問い合わせの内容は、返信と不具合の調査・改善のためだけに使い、法令にもとづく場合を除き第三者に提供しません。フォームの情報は Google のサービスに保存されます。対応に必要な間だけ保管し、削除のご依頼にも応じます。</p>
  </section>
  <section aria-labelledby="children">
    <h2 id="children">9. お子さまの利用</h2>
    <p>本アプリは、お子さまを含むどなたからも個人情報を集めません。</p>
  </section>
  <section aria-labelledby="changes">
    <h2 id="changes">10. このポリシーの変更</h2>
    <p>機能の追加（たとえば iCloud での同期）や法令の変更にあわせて、このポリシーを変更することがあります。変更するときは、このページを更新し、ページ上部の日付を改めます。</p>
  </section>
  <section aria-labelledby="contact">
    <h2 id="contact">11. お問い合わせ先</h2>
    <p>{OWNER}<br><a href="../contact/">お問い合わせのページを開く</a></p>
  </section>'''

INDEX = f'''  <p>{APP}は、毎日のお金の出入りを、帳面に一行ずつ綴るように記録する iPhone の家計簿です。記録は iPhone の中だけに残り、アカウントの登録もいりません。</p>
  <div class="price-slip" role="group" aria-label="価格">
    <span>アプリ本体</span><span class="amount">無料</span>
  </div>
  <div class="price-slip" role="group" aria-label="プレミアムの価格">
    <span>プレミアム（買い切り）<br><span class="small">月の予算・グラフ・Face ID のロック・カテゴリの追加</span></span><span class="amount">500円</span>
  </div>
  <p class="small">記録・集計・CSV の書き出しと、最初からあるカテゴリの名前の変更・並べ替え・削除は、購入しなくても無料で使えます。プレミアムは一度の購入で、以後ずっと使えます（継続課金ではありません）。価格は App Store の表示が正です。</p>
  <ul class="links">
    <li><a href="privacy/">プライバシーポリシー<span>家計のデータは iPhone の中だけに保存します</span></a></li>
    <li><a href="support/">サポート<span>よくある質問</span></a></li>
    <li><a href="contact/">お問い合わせ<span>{OWNER}</span></a></li>
  </ul>'''

SUPPORT = '''  <section aria-labelledby="faq">
    <h2 id="faq">よくある質問</h2>
    <h3>記録はどこに保存されますか</h3>
    <p>お使いの iPhone の中だけです。開発者のサーバーには送りません。iCloud でほかの端末と同期する機能もありません。</p>
    <h3>機種変更したら記録は引き継げますか</h3>
    <p>iPhone のバックアップ（iCloud バックアップやパソコンへのバックアップ）から新しい iPhone に移すと、記録も一緒に移ります。念のため、設定の「CSVで書き出す」で記録をファイルに残しておくこともできます。</p>
    <h3>プレミアムでは何ができますか</h3>
    <p>月の予算、グラフ、Face ID のロック、カテゴリの追加が使えるようになります。価格は500円の買い切りで、継続課金ではありません。記録・集計・CSV の書き出しと、最初からあるカテゴリの名前の変更・並べ替え・削除は、購入しなくても使えます。</p>
    <h3>返金などで購入が取り消されたら、追加したカテゴリはどうなりますか</h3>
    <p>追加したカテゴリと、それを使った記録は消えません。そのまま使えます。新しくカテゴリを追加することだけができなくなります。</p>
    <h3>機種変更や再インストールのあと、プレミアムを使うには</h3>
    <p>同じ Apple アカウントでサインインして、設定の「購入を復元」を押してください。もう一度お支払いいただく必要はありません。復元にはインターネット接続が必要です。</p>
    <h3>家族とプレミアムを共有できますか</h3>
    <p>ファミリー共有には対応していません。記録も端末ごとに別々です。</p>
    <h3>月の開始日（給料日など）を変えるとどうなりますか</h3>
    <p>過去の月も含めて、すべての集計月の期間と集計結果が、新しい開始日で計算し直されます。取引の日付は変わりません。</p>
    <h3>「集計月の名前」とは何ですか</h3>
    <p>開始日が1日以外のとき、集計月を開始日の月で呼ぶか（当月）、終わりの日の月で呼ぶか（翌月）を選べます。たとえば開始日が25日なら、11月25日〜12月24日を「11月」と呼ぶか「12月」と呼ぶかです。呼び方だけが変わり、集計の結果は変わりません。</p>
    <h3>記録するときの音を消したい</h3>
    <p>設定の「記録の音」をオフにしてください。iPhone を消音モードにしているときも鳴りません。</p>
    <h3>ロックを使えないと表示されます</h3>
    <p>ロックには、iPhone のパスコードの設定が必要です。iPhone の「設定」でパスコードを設定してください。</p>
  </section>
  <p>解決しないときは <a href="../contact/">お問い合わせ</a> へどうぞ。</p>'''

if FORM_URL:
    FORM_BLOCK = f'''  <p><a class="button" href="{FORM_URL}">フォームを開く</a></p>
  <p class="small">Google のページが開きます。</p>'''
else:
    FORM_BLOCK = '''  <p class="notice">お問い合わせのフォームは準備中です。公開までにこのページに掲載します。</p>'''

CONTACT = f'''  <!-- お問い合わせフォームの URL はこのサイトでは build.py の FORM_URL の1か所だけ。 -->
  <p>お問い合わせは、Google フォームで受け付けています。iPhone の機種と iOS のバージョン、{APP}のバージョン、何をしたときにどうなったかを書いていただくと、調べるのが早くなります。金額やメモなど、家計の明細は書かないでください。</p>
{FORM_BLOCK}'''

def write(rel, html):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

write("index.html", page(0, APP, "一行ずつ綴る家計簿", INDEX, "", f"毎日のお金の出入りを、帳面に一行ずつ綴るように記録する iPhone の家計簿「{APP}」。"))
write("privacy/index.html", page(1, "プライバシーポリシー", f"iOS アプリ「{APP}」で扱う情報について", PRIVACY, "privacy/", f"iOS アプリ「{APP}」のプライバシーポリシーです。"))
write("support/index.html", page(1, "サポート", f"{APP}のよくある質問", SUPPORT, "support/", f"{APP}のサポートとよくある質問。"))
write("contact/index.html", page(1, "お問い合わせ", OWNER, CONTACT, "contact/", f"{APP}へのお問い合わせ。"))
print("built")
