# PDF確認用のフォント代替設定

Wordには大学指定のMS 明朝、見出しには仮のMS ゴシックを設定している。Linux環境にそのフォントがない場合に、PDF出力だけでNoto Serif CJK JP / Noto Sans CJK JPへ代替する設定をpdf-fonts.confに記録した。指定フォントをPDFへ埋め込んだものではない。

出力時はリポジトリ直下から `FONTCONFIG_FILE="$PWD/tools/pdf-fonts.conf"` をレンダラーの環境変数に指定する。Wordは初期生成スクリプトで作り直さず、最新版を直接編集する。出力後はPDFの全ページを画像で確認する。

40字×30行はOOXMLのdocGrid（linesAndChars、linePitch=448、charSpace=0）と本文幅8400twip・本文高13440twipで設定。本文10.5ポイント、A4縦。余白は指定がなかったためこのグリッドに合う仮値とした。MSフォントのあるWindows版Wordで、ページ設定の表示と最終レイアウトを確認する必要がある。


## 原著報告値からのグラフ作成

`make_figures.py`は`figures/`のCSVを読み、同じ場所にPNG2点を書き出す。python、matplotlib、Noto Sans CJK JPが必要。リポジトリ直下で `python tools/make_figures.py` を実行する。WordやPDFは変更しない。図1の値は谷川ら（2020）の結果本文p.70と図3p.72、図2は浅野ら（2021）のTable 4のモデル2に基づく。数値は再解析していない。図1の誤差線は標準偏差、図2は95％信頼区間で、意味は異なる。
