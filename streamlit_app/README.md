# ConstructAI: Document Chatbot 🧱

![ConstructAI Banner] # Placeholder for a banner image

Welcome to **ConstructAI**, your intelligent assistant for navigating construction documents! This Streamlit application leverages the power of Google Gemini to provide instant answers to your questions based on the content of your TXT, PDF, or DOCX files.

## ✨ Features that Build!

-   **🏗️ Multi-format Document Upload:** Easily upload your blueprints, specifications, and reports in TXT, PDF, or DOCX formats.
-   **📝 Intelligent Text Extraction:** ConstructAI skillfully pulls out the key information from your documents.
-   **☁️ Secure Cloud Storage:** Your documents are safely stored in Firebase Storage.
-   **🧠 Conversational AI:** Chat with a Gemini model to get precise answers and insights from your document content.
-   **🔄 Continuous Conversation:** Ask follow-up questions and have a seamless chat experience.
-   **🏗️🧱 Intuitive Interface:** A clean and easy-to-navigate tabbed interface.

## 🚧 Prerequisites - Get Your Tools Ready!

To get ConstructAI up and running, you'll need:

-   Python 3.7+ (`python --version` to check)
-   pip (Python package installer - `pip --version` to check)
-   A Google Cloud project with Firebase enabled. If you don't have one, create one [here](https://console.cloud.google.com/).
-   A Firebase Storage bucket created within your project. Learn how to get started with Storage [here](https://firebase.google.com/docs/storage/web/start).
-   A Firebase service account key with the necessary permissions to access Firebase Storage. Find out about managing service accounts [here](https://cloud.google.com/docs/authentication/managed-service-accounts).
-   A Google Gemini API key. Get yours from the Google AI Studio [here](https://aistudio.google.com/app/apikey).

## 👷 Setup - Let's Get Building!

1.  **Clone the ConstructAI repository (if applicable):**
    ```bash
    # If the project is in a repository
    git clone <repository_url>
    cd <repository_directory>/streamlit_app
    ```
    *(If you are working in a local directory, navigate to the `streamlit_app` directory.)*

2.  **Forge a virtual environment (highly recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```

3.  **Install the necessary construction tools (dependencies):**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Secure Your Blueprints (Firebase and Gemini credentials):**
    Create a hidden directory named `.streamlit` inside the `streamlit_app` directory.
    Inside `.streamlit`, create a file named `secrets.toml`.

    Populate `secrets.toml` with your actual credentials in the following format:

    ```toml
    # API Keys for Intelligence
    [api_keys]
    gemini_api_key = "YOUR_GEMINI_API_KEY"

    # Firebase Configuration for Storage
    [firebase]
    storage_bucket = "your-firebase-project-id.firebasestorage.app" # Double-check this in your Firebase Console -> Storage

    [firebase.credentials]
    type = "service_account"
    project_id = "your-firebase-project-id"
    private_key_id = "YOUR_PRIVATE_KEY_ID"
    private_key = '''-----BEGIN PRIVATE KEY-----
YOUR_ENTIRE_PRIVATE_KEY_CONTENT_HERE
-----END PRIVATE KEY-----''' # Use triple quotes for multiline key
    client_email = "your-service-account-email"
    client_id = "YOUR_CLIENT_ID"
    auth_uri = "https://accounts.google.com/o/oauth2/auth"
    token_uri = "https://oauth2.googleapis.com/token"
    auth_provider_x509_cert_url = "https://www.googleapis.com/oauth2/v1/certs"
    client_x509_cert_url = "https://www.googleapis.com/robot/v1/metadata/x509/your-service-account-email"
    # universe_domain = "googleapis.com" # Uncomment if needed based on your Firebase setup
    ```

    **Crucial:** Add `.streamlit/secrets.toml` to your `.gitignore` file! We don't want your sensitive credentials in version control.

## 🚀 Running the ConstructAI Machine!

1.  Open your terminal and navigate to the `streamlit_app` directory.

2.  Launch the ConstructAI application:
    ```bash
    streamlit run app.py
    ```

3.  ConstructAI will open in your default web browser, ready to help you chat with your documents!

## 🤝 Contributing

Feel free to contribute to making ConstructAI even more amazing! Fork the repository, make your changes, and submit a pull request.

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details. 