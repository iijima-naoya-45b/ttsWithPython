# ttsWithPython

### cmd集

```py
python3 -m venv venv
```

`python3`: Python3を使う。

`-m venv`: venvモジュールを使って仮想環境を作る。

`venv`: 作成される仮想環境のディレクトリ名（local環境のようなものをここで生成）。

```py
pip install fastapi uvicorn pyttsx3
```

`pip`: Pythonのパッケージ管理ツール。

`fastapi`: Web API を高速に構築できるフレームワーク。

`uvicorn`: FastAPIのサーバーとして使えるASGIサーバー。

`pyttsx3`: 音声合成（TTS：Text to Speech）ライブラリ。

```py
source venv/bin/activate
```

`source`: 指定したスクリプトを現在のシェルで実行。

`venv/bin/activate`: 仮想環境をアクティベートするスクリプト。

```py
uvicorn app.main:app --reload
```

`uvicorn`: サーバーを起動するコマンド。

`main:app`:

`main`: main.pyというファイル（拡張子 .py は不要）。

`app`: main.pyの中にあるFastAPIアプリのインスタンス名（例：app = FastAPI()）。

`--reload`: ソースコードの変更を自動で検知して再起動（開発時に便利）。

### フォルダ構成
```
ttsWithPython/                       # プロジェクトのルートディレクトリ（プロジェクト名）
├── app/                             # アプリケーション本体を構成するディレクトリ（API, ロジック, モデル等をまとめる）
│   ├── __init__.py                  # このディレクトリをPythonパッケージとして扱うための初期化ファイル
│   ├── main.py                      # FastAPIアプリのエントリーポイント。FastAPI() を生成しルータなどを登録
│   ├── models/                      # データモデル（例：Pydanticモデル、DBモデルなど）を管理するディレクトリ
│   │   ├── __init__.py              # モデルモジュールの初期化ファイル
│   │   └── tts_models.py            # TTS関連のリクエスト/レスポンス用のスキーマ定義
│   ├── routers/                     # APIルート（エンドポイント）を定義するディレクトリ
│   │   ├── __init__.py              # ルーターパッケージ初期化ファイル
│   │   ├── tts.py                   # /tts のエンドポイントを定義するルーター
│   │   └── health.py                # /health チェック用のルーター
│   ├── services/                    # ビジネスロジック（TTS処理など）を実装する層
│   │   ├── __init__.py              # サービスモジュールの初期化ファイル
│   │   └── tts_service.py           # TTS音声合成のロジックを提供する関数など
│   ├── utils/                       # 補助的な共通関数（ファイル操作、変換など）をまとめるディレクトリ
│   │   ├── __init__.py
│   │   └── audio_utils.py           # 音声ファイルの保存・読み込みなどの補助処理
│   ├── config/                      # 環境設定や設定モデル（例：PydanticのSettings）を定義
│   │   ├── __init__.py
│   │   └── settings.py              # 環境変数読み込み用のクラス（Pydantic BaseSettings を利用）
│   ├── middlewares/                # FastAPIのミドルウェア（CORS、ログ、トークン認証など）
│   │   ├── __init__.py
│   │   └── logging_middleware.py    # リクエスト/レスポンスのロギングを行うミドルウェアなど
│   └── dependencies/               # 共通の依存関係（例：DB接続、トークン認証など）をまとめる
│       ├── __init__.py
│       └── auth.py                  # 認証関連の Depends() 定義（例：JWTトークンの検証など）
├── tests/                           # テストコードを格納するディレクトリ（pytestなどで実行）
│   ├── __init__.py                  # テスト用パッケージとして扱うための初期化ファイル
│   └── test_main.py                 # main.py に対応するテストファイル（APIの動作検証などを書く）
├── venv/                            # Python仮想環境（`python -m venv venv` で作成された環境。Git管理対象外）
├── requirements.txt                 # 必要なパッケージを記載するファイル（`pip install -r`で使用）
├── .env                             # 環境変数ファイル（APIキーやポート番号などを記載。dotenvで読み込む）
├── .gitignore                       # Git管理から除外するファイルやディレクトリ（venv/, .env, __pycache__ など）
└── README.md                        # プロジェクトの概要、セットアップ手順、API説明などを記載するドキュメント
```