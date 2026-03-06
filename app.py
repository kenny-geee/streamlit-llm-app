from dotenv import load_dotenv
load_dotenv()

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

# --- 1. LLMから回答を取得する関数の定義 ---
def get_expert_response(input_text, selected_role):
    """
    入力テキストとラジオボタンでの選択値を引数として受け取り、
    LLMからの回答を戻り値として返す関数
    """
    # 推奨されている invoke() を使用するため、モデルを定義
    llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
    
    # 選択された専門家に応じてシステムメッセージ（LLMの振る舞い）を変更
    if selected_role == "ITエンジニア":
        system_prompt = "あなたは優秀なITエンジニアです。ITやプログラミングに関する質問に、論理的かつ分かりやすく答えてください。"
    else:
        system_prompt = "あなたは経験豊富なプロの料理人です。料理のレシピや調理のコツについて、実践的かつ専門的なアドバイスを提供してください。"
        
    # 会話のメッセージリストを作成
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=input_text)
    ]
    
    # 現在推奨されている invoke メソッドで実行し、結果を取得
    result = llm.invoke(messages)
    
    # LLMからの回答テキストのみを返す
    return result.content


# --- 2. 画面のUI構築 ---
# アプリのタイトル
st.title("専門家AIアシスタント")

# アプリの概要や操作方法のテキスト
st.write("このアプリは、入力した質問に対してAIが指定した専門家として回答してくれるアプリです。（回答の出力までには少し時間がかかります。）")
st.write("##### 使い方")
st.write("1. 相談したい専門家の種類を選択してください。")
st.write("2. 質問を入力して「実行」ボタンを押してください。")

# ラジオボタンで専門家を選択する機能を実装
selected_item = st.radio(
    "専門家の種類を選択してください。",
    ["ITエンジニア", "プロの料理人"]
)

# 画面の区切り線
st.divider()

# 入力フォーム
input_message = st.text_input(label="質問したい内容を入力してください。")

# 実行ボタンが押されたときの処理
if st.button("実行"):
    st.divider()
    
    # 入力フォームが空でないかのチェック
    if input_message:
        # 関数を呼び出して回答を取得する
        answer = get_expert_response(input_message, selected_item)
        
        # 画面に回答を表示
        st.write("##### 回答:")
        st.write(answer)
    else:
        # 入力がない場合はエラーメッセージを表示
        st.error("質問するテキストを入力してから「実行」ボタンを押してください。")