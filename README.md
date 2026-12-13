# မြန်မာ့ဗေဒင် — Web App

This is the first Streamlit web version of the supplied CustomTkinter application.

## Included
- Gregorian birth-date input in `DD/MM/YYYY` format
- Myanmar year conversion through the existing `burmesedate` package
- Maharbote calculation using the original sequence `[1, 4, 7, 3, 6, 2, 5]`
- Nakhat calculation using Myanmar year modulo 3
- Separate weekday selection and the original spouse-day mapping
- Burmese explanations for Maharbote, Nakhat, and spouse compatibility

## Run on your computer

1. Install Python.
2. Open a terminal in this folder.
3. Create and activate a virtual environment (recommended).
4. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

The app will open in your browser, usually at `http://localhost:8501`.

## Publish it for everyone

1. Create a GitHub account at https://github.com/ if you do not already have one.
2. Create a **public** repository, for example `myanmar-fortune-webapp`.
3. Upload `app.py`, `requirements.txt`, and `README.md` to the repository.
4. Open https://share.streamlit.io/ and sign in with GitHub.
5. Choose **Create app**, select your repository, branch, and `app.py`, then deploy.
6. After deployment, Streamlit provides a public URL that you can share.

## Important calculation note

The original desktop code asks the user to select the weekday separately from the entered Gregorian date. This web version preserves that behavior. It does not automatically verify that the selected weekday matches the date.

Before public launch, test several known birth dates against your desktop program. The `burmesedate` package must install successfully in the deployment environment.
