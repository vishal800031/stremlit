A simple Streamlit web application that fetches and displays GitHub user details using the GitHub REST API.

# Features
-> Search GitHub users by username 
-> Display profile information:
    - Name  
    - Bio  
    - Location  
    - Public repositories count  
    - Followers and Following count  
    - Profile picture with clickable GitHub link 
-> Interactive and minimal UI built with Streamlit  

# Tech Stack
-> Python – Core language  
-> Streamlit – Frontend web app framework  
-> Requests – For API calls  
-> GitHub REST API – Data source  


## Installation and Usage
1. Clone the repository
 

2. Create virtual environment (optional but recommended)

    python -m venv venv
    source venv/bin/activate    # On Linux/Mac
    venv\Scripts\activate       # On Windows

3. Install dependencies

   pip install -r requirements.txt

4. Run the Streamlit app

   streamlit run app.py


# interface of web app
<img width="1754" height="897" alt="image" src="https://github.com/user-attachments/assets/27d1d5e0-e225-4be2-804d-0febd64dd697" />

Two tabs are available 1.👤 Profile    2.📂 Repositories

<img width="1918" height="917" alt="image" src="https://github.com/user-attachments/assets/d86ca857-f5c0-467b-9aee-0b2eaf9c5077" />

CLick on 📂 Repositories and select a particular Repository to see the details.
<img width="1919" height="915" alt="image" src="https://github.com/user-attachments/assets/bc50737b-d33a-480c-af8a-704142079fed" />

