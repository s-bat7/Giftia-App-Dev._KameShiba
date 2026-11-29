# function_app.py — Azure 関数アプリの入口
# main.py の FastAPI（app）を、そのまま関数アプリで動かすための包み紙。
# ローカルでは今まで通り uvicorn main:app --reload で動かす（このファイルは使わない）。

import azure.functions as func

from main import app as fastapi_app

# AuthLevel.ANONYMOUS：画面から鍵なしで呼べるようにする（今までのローカルと同じ）
app = func.AsgiFunctionApp(app=fastapi_app, http_auth_level=func.AuthLevel.ANONYMOUS)
