import streamlit as st
import requests

BASE_URL = "https://api.github.com"

# Functions
def fetch_user_details(username: str):
    url = f"{BASE_URL}/users/{username}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "VishalApp"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        return response.json()
    else:
        st.error(f"GitHub API error {response.status_code}")
        return None

def fetch_user_repos(username: str):
    url = f"{BASE_URL}/users/{username}/repos"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "VishalApp"
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        repos = response.json()
        result = []
        for repo in repos:
            result.append({
                "name": repo["name"],
                "description": repo.get("description") or "No description",
                "stars": repo["stargazers_count"],
                "forks": repo["forks_count"],
                "language": repo["language"],
                "url": repo["html_url"]
            })
        return result
    else:
        return []

# Streamlit UI
st.set_page_config(page_title="GitHub User Info", page_icon="🕵️‍♂️", layout="centered")
st.title("🕵️‍♂️ GitHub User Info")

username = st.text_input("Enter GitHub username", placeholder="e.g. torvalds")

if st.button("Fetch Info"):
    if username.strip() == "":
        st.warning("Please enter a valid username.")
    else:
        with st.spinner("Fetching user data from GitHub..."):
            user_data = fetch_user_details(username)

        if user_data:
            # Tabs for Profile & Repositories
            tab1, tab2 = st.tabs(["👤 Profile", "📂 Repositories"])

            with tab1:
                col1, col2 = st.columns([1, 2])
                with col1:
                    st.image(user_data.get("avatar_url"), width=150)
                with col2:
                    st.subheader(user_data.get("name") or "No name provided")
                    st.write(f"**Username:** {user_data.get('login')}")
                    st.write(f"**Bio:** {user_data.get('bio') or 'No bio'}")
                    st.write(f"**Followers:** {user_data.get('followers')}")
                    st.write(f"**Following:** {user_data.get('following')}")
                    st.write(f"**Public Repos:** {user_data.get('public_repos')}")
                    st.write(f"**Company:** {user_data.get('company') or 'Not provided'}")
                    st.write(f"**Blog:** {user_data.get('blog') or 'Not provided'}")
                    st.write(f"[View Profile]({user_data.get('html_url')})")

            with tab2:
                repos = fetch_user_repos(username)
                if repos:
                    st.subheader("Repositories")
                    # Sort repos by stars (descending)
                    repos = sorted(repos, key=lambda x: x["stars"], reverse=True)
                    for repo in repos:
                        with st.expander(f"📌 {repo['name']}"):
                            st.write(repo['description'])
                            st.write(f"⭐ Stars: {repo['stars']} | 🍴 Forks: {repo['forks']} | 🖥 Language: {repo['language']}")
                            st.write(f"[🔗 Open Repo]({repo['url']})")
                else:
                    st.info("No repositories found or user has none.")
