import streamlit as st
import os
from streamlit_pdf_viewer import pdf_viewer

st.set_page_config(page_title="文件預覽", layout="wide")

# 設定儲存資料夾與固定檔名（確保每次上傳都會覆蓋舊檔）
UPLOAD_DIR = "uploaded_files"
os.makedirs(UPLOAD_DIR, exist_ok=True)
CURRENT_FILE_INFO = os.path.join(UPLOAD_DIR, "current_file.txt")

# --- 側邊欄：管理員上傳區 ---
with st.sidebar:
    st.header("🔒 管理員更新區")
    # 預設密碼為 1234，你可以直接修改下方的 "1234"
    password = st.text_input("輸入管理密碼以更新檔案", type="password")
    
    if password == "1234":
        uploaded_file = st.file_uploader("上傳新的 PDF 或圖片", type=["pdf", "png", "jpg", "jpeg"])
        if uploaded_file is not None:
            # 清除資料夾內的舊檔案
            for old_file in os.listdir(UPLOAD_DIR):
                os.remove(os.path.join(UPLOAD_DIR, old_file))
            
            # 儲存新檔案
            file_path = os.path.join(UPLOAD_DIR, uploaded_file.name)
            with open(file_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # 記錄目前最新的檔案名稱
            with open(CURRENT_FILE_INFO, "w", encoding="utf-8") as f:
                f.write(uploaded_file.name)
                
            st.success("✅ 更新成功！已覆蓋舊檔案。")
            st.rerun()
    elif password != "":
        st.error("密碼錯誤")

# --- 主畫面：公開預覽區 ---
st.title("📄 最新文件 / 圖片展示")

if os.path.exists(CURRENT_FILE_INFO):
    with open(CURRENT_FILE_INFO, "r", encoding="utf-8") as f:
        latest_filename = f.read().strip()
    
    latest_filepath = os.path.join(UPLOAD_DIR, latest_filename)
    
    if os.path.exists(latest_filepath):
        st.caption(f"目前顯示檔案：{latest_filename}")
        ext = latest_filename.split(".")[-1].lower()
        
        if ext == "pdf":
            pdf_viewer(latest_filepath)
        elif ext in ["png", "jpg", "jpeg"]:
            st.image(latest_filepath, use_container_width=True)
else:
    st.info("目前尚未上傳任何檔案。請點擊左上角「>」展開側邊欄，輸入密碼後上傳。")
