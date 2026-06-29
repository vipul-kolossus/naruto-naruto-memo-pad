import streamlit as st
import json
import os
from datetime import datetime

st.set_page_config(page_title="Memo Pad", page_icon="📝", layout="centered")

st.markdown("""
<style>
    .main { background-color: #ffffff; }
    .stApp { background-color: #f8f9fa; }
    .memo-card {
        background: #ffffff;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 12px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }
    .memo-title {
        font-size: 1.1em;
        font-weight: 600;
        color: #1a1a1a;
        margin-bottom: 4px;
    }
    .memo-body {
        color: #444444;
        white-space: pre-wrap;
        margin-bottom: 8px;
    }
    .memo-date {
        font-size: 0.75em;
        color: #999999;
    }
    h1 { color: #1a1a1a; }
</style>
""", unsafe_allow_html=True)

MEMO_FILE = "memos.json"


def load_memos():
    if os.path.exists(MEMO_FILE):
        with open(MEMO_FILE, "r") as f:
            return json.load(f)
    return []


def save_memos(memos):
    with open(MEMO_FILE, "w") as f:
        json.dump(memos, f, indent=2)


if "memos" not in st.session_state:
    st.session_state.memos = load_memos()

if "edit_index" not in st.session_state:
    st.session_state.edit_index = None


def add_memo(title, body):
    memo = {
        "id": datetime.now().isoformat(),
        "title": title.strip(),
        "body": body.strip(),
        "created_at": datetime.now().strftime("%b %d, %Y %H:%M"),
    }
    st.session_state.memos.insert(0, memo)
    save_memos(st.session_state.memos)


def delete_memo(idx):
    st.session_state.memos.pop(idx)
    save_memos(st.session_state.memos)


def update_memo(idx, title, body):
    st.session_state.memos[idx]["title"] = title.strip()
    st.session_state.memos[idx]["body"] = body.strip()
    st.session_state.memos[idx]["updated_at"] = datetime.now().strftime("%b %d, %Y %H:%M")
    save_memos(st.session_state.memos)
    st.session_state.edit_index = None


# Header
st.title("📝 Memo Pad")
st.markdown("---")

# Add / Edit form
if st.session_state.edit_index is not None:
    idx = st.session_state.edit_index
    memo = st.session_state.memos[idx]
    st.subheader("Edit Memo")
    with st.form("edit_form", clear_on_submit=True):
        title = st.text_input("Title", value=memo["title"])
        body = st.text_area("Note", value=memo["body"], height=150)
        col1, col2 = st.columns(2)
        with col1:
            submitted = st.form_submit_button("Save Changes", use_container_width=True)
        with col2:
            cancelled = st.form_submit_button("Cancel", use_container_width=True)
        if submitted and title:
            update_memo(idx, title, body)
            st.rerun()
        if cancelled:
            st.session_state.edit_index = None
            st.rerun()
else:
    st.subheader("New Memo")
    with st.form("add_form", clear_on_submit=True):
        title = st.text_input("Title", placeholder="Memo title...")
        body = st.text_area("Note", placeholder="Write your note here...", height=150)
        submitted = st.form_submit_button("Add Memo", use_container_width=True)
        if submitted and title:
            add_memo(title, body)
            st.rerun()
        elif submitted and not title:
            st.warning("Please enter a title.")

st.markdown("---")

# Search
if st.session_state.memos:
    search = st.text_input("Search memos", placeholder="Type to search...")
    memos_to_show = [
        (i, m) for i, m in enumerate(st.session_state.memos)
        if not search or search.lower() in m["title"].lower() or search.lower() in m["body"].lower()
    ]

    st.markdown(f"**{len(memos_to_show)} memo(s)**")

    for idx, memo in memos_to_show:
        with st.container():
            st.markdown(f"""
            <div class="memo-card">
                <div class="memo-title">{memo['title']}</div>
                <div class="memo-body">{memo['body']}</div>
                <div class="memo-date">Created: {memo['created_at']}{' · Updated: ' + memo.get('updated_at', '') if memo.get('updated_at') else ''}</div>
            </div>
            """, unsafe_allow_html=True)
            col1, col2 = st.columns([1, 1])
            with col1:
                if st.button("Edit", key=f"edit_{idx}", use_container_width=True):
                    st.session_state.edit_index = idx
                    st.rerun()
            with col2:
                if st.button("Delete", key=f"del_{idx}", use_container_width=True):
                    delete_memo(idx)
                    st.rerun()
else:
    st.info("No memos yet. Create your first memo above!")
